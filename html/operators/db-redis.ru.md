# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L16778) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L16295) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Содержание

- [Соединения и параметры](#purpose-connection)
- [Команды и аргументы](#purpose-commands)
- [Ответы и разбор протокола](#purpose-replies)
- [Асинхронные события и callback](#purpose-async)
- [Строки и буферы](#purpose-strings)
- [Служебные операции](#purpose-resources)

<a id="purpose-connection"></a>
## Соединения и параметры

Синхронный контекст выполняет команды с ожиданием ответа. Асинхронный контекст подключают к циклу событий; callbacks сообщают о подключении, отключении и ответах.

### Асинхронное подключение

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `fn`, `userdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17514)

  **Фрагмент исходного примера:**

  ```c
  }

  int main (int argc, char **argv) {
      signal(SIGPIPE, SIG_IGN);

      redisAsyncContext *c = redisAsyncConnect("127.0.0.1", 6379);
      if (c->err) {
          /* Let *c leak for now... */
          printf("Error: %s\n", c->errstr);
          return 1;
      }

      redisPollAttach(c);
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L17514):**

  ```lm2
  db\redis\hiredis\redisAsyncConnect(input_ip input_port)
  ```

  **Реализация C:** [async.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-201)

  Источник: [async.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:17507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507) · [example-poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0c4e7861afb94ae4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:120 (hiredis: redisAsyncConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:17507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507)

- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17547)

  **Форма вызова [`redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L17547):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [async.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-207)

  Источник: [async.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_83edad76e9bec3a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:121 (hiredis: redisAsyncConnectBind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17554)

  **Форма вызова [`redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17554):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [async.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-215)

  Источник: [async.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_09de4a221fa36d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:122 (hiredis: redisAsyncConnectBindWithReuse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16936)

  **Форма вызова [`redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16936):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectUnix(input_path)
  ```

  **Реализация C:** [async.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-224)

  Источник: [async.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:16931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16931)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ecfffa584a16868).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:124 (hiredis: redisAsyncConnectUnix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:16931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16931)

- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19711)

  function, прокси-сервер для Hiredis

  **Форма вызова [`redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19711):**

  ```lm2
  db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
  ```

  <a id="worked-capi_6ec48896532c5ceb"></a>
  **Пример на LMX · `redisAsyncConnectWithOptions`**

  Сохраним адрес, возвращённый `redisAsyncConnectWithOptions`, и проверим его перед обращением к данным.

  ```lm2
  @db\redis\hiredis\redisAsyncContext: address := db\redis\hiredis\redisAsyncConnectWithOptions(options)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [async.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-172)

  Источник: [async.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704) · [async.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6ec48896532c5ceb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:119 (hiredis: redisAsyncConnectWithOptions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704)

- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L19806)

  Пытается полностью отключиться от Redis, то есть останавливает выдачу новых команд, но пытается очистить output buffer и выполнить callback для всех оставшихся ответов. Когда эта function вызывается из callback, ответов может быть больше, и мы можем безопасно отложить отключение до redisProcessCallbacks(). В противном случае мы сможем немедленно отключиться только тогда, когда нет ожидающих callback.

  **Фрагмент исходного примера:**

  ```c
      redisReply *reply = r;
      if (reply == NULL) return;
      printf("argv[%s]: %s\n", (char*)privdata, reply->str);

      /* Disconnect after receiving the reply to GET */
      redisAsyncDisconnect(c);
  }

  void connectCallback(const redisAsyncContext *c, int status) {
      if (status != REDIS_OK) {
          printf("Error: %s\n", c->errstr);
          exit_loop = 1;
          return;
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L19806):**

  ```lm2
  db\redis\hiredis\redisAsyncDisconnect(input_ac)
  ```

  **Реализация C:** [async.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-460)

  Источник: [async.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-454) · [async.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_58e2fd3c29629174).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:131 (hiredis: redisAsyncDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L19825)

  **Форма вызова [`redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L19825):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
  ```

  **Реализация C:** [async.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-776)

  Источник: [async.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4c8f658626d0a607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:137 (hiredis: redisAsyncHandleTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18125)

  **Фрагмент исходного примера:**

  ```c
      printf("Error: %s\n", c->errstr);
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18125):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-252)

  Источник: [async.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18118) · [example-poll.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ef18b315062a682b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:125 (hiredis: redisAsyncSetConnectCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18118)

- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18137)

  **Форма вызова [`redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L18137):**

  ```lm2
  db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
  ```

  **Реализация C:** [async.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-256)

  Источник: [async.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:18130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dd0ed4396cfc86f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:126 (hiredis: redisAsyncSetConnectCallbackNC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:18130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18130)

- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18149)

  **Фрагмент исходного примера:**

  ```c
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  }
  return 0;
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L18149):**

  ```lm2
  db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-260)

  Источник: [async.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:18142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18142) · [example-poll.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_06aaf1ab1be2401e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:127 (hiredis: redisAsyncSetDisconnectCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:18142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18142)

- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18198)

  **Форма вызова [`redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18198):**

  ```lm2
  db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
  ```

  **Реализация C:** [async.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1017)

  Источник: [async.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:18190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18190)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2e09b5ef036246fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:130 (hiredis: redisAsyncSetTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:18190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18190)

- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17502)

  **Фрагмент исходного примера:**

  ```c

  int port = (argc > 2) ? atoi(argv[2]) : 6379;

  struct timeval timeout = { 1, 500000 }; // 1.5 seconds
  if (isunix) {
      c = redisConnectUnixWithTimeout(hostname, timeout);
  } else {
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17502):**

  ```lm2
  db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
  ```

  **Реализация C:** [hiredis.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-929)

  Источник: [hiredis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:17494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494) · [example.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b8a2746a2ea4b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:308 (hiredis: redisConnectUnixWithTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:17494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494)

- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17609)

  **Фрагмент исходного примера:**

  ```c

  struct timeval timeout = { 1, 500000 }; // 1.5 seconds
  if (isunix) {
      c = redisConnectUnixWithTimeout(hostname, timeout);
  } else {
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
      } else {
          printf("Connection error: can't allocate redis context\n");
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L17609):**

  ```lm2
  db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
  ```

  **Реализация C:** [hiredis.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-891)

  Источник: [hiredis.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:17599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17599) · [example.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_13bae3d6d987b06a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:301 (hiredis: redisConnectWithTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:17599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17599)

- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18476)

  **Форма вызова [`redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18476):**

  ```lm2
  db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
  ```

  **Реализация C:** [net.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-265)

  Источник: [net.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:18469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b9af3248c2275f09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18307)

  **Форма вызова [`redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18307):**

  ```lm2
  db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
  ```

  **Реализация C:** [net.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-455)

  Источник: [net.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_08d3713f7c867bd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17816)

  **Форма вызова [`redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17816):**

  ```lm2
  db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  Источник: [libev.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_54cea881b9a358c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L17722)

  **Форма вызова [`redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L17722):**

  ```lm2
  db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
  ```

  **Реализация в заголовке:** [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:17716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17716)

  Источник: [libev.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:17716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17716)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b3e309904b2c4613).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17823)

  **Форма вызова [`redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17823):**

  ```lm2
  db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  Источник: [libevent.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11c24d239d2f500f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17830)

  **Форма вызова [`redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17830):**

  ```lm2
  db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  Источник: [libhv.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_078c112a5b96652b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19770)

  **Форма вызова [`redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L19770):**

  ```lm2
  db\redis\hiredis\redisLibhvTimeout(input_timer)
  ```

  **Реализация в заголовке:** [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:19766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19766)

  Источник: [libhv.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:19766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19766)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f74289522acbe4c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17855)

  **Форма вызова [`redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17855):**

  ```lm2
  db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
  ```

  **Реализация в заголовке:** [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17848)

  Источник: [libsdevent.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17848)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ed609415ae2b81f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18603)

  **Форма вызова [`redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L18603):**

  ```lm2
  db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:18594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18594)

  Источник: [libsdevent.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:18594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18594)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02bca6d5c05d6513).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17837)

  **Форма вызова [`redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17837):**

  ```lm2
  db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  Источник: [libuv.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2525806e8b941f68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L18689)

  **Форма вызова [`redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L18689):**

  ```lm2
  db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
  ```

  **Реализация в заголовке:** [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:18683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18683)

  Источник: [libuv.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:18683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18683)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51f37cf36ff3fa1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17844)

  **Форма вызова [`redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L17844):**

  ```lm2
  db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  Источник: [redismoduleapi.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a9e5f631d07221ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L17762)

  **Форма вызова [`redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L17762):**

  ```lm2
  db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17756)

  Источник: [redismoduleapi.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17756)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5e9bf1dc624607b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18483)

  Установите опцию socket TCP_USER_TIMEOUT.

  **Форма вызова [`redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L18483):**

  ```lm2
  db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
  ```

  **Реализация C:** [hiredis.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-967)

  Источник: [hiredis.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-966) · [hiredis.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:18469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fab36c0cf739fdb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:327 (hiredis: redisSetTcpUserTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:18469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469)

- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18315)

  Установите timeout чтения/записи для блокирующего socket.

  **Форма вызова [`redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L18315):**

  ```lm2
  db\redis\hiredis\redisSetTimeout(input_c input_tv)
  ```

  **Реализация C:** [hiredis.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-951)

  Источник: [hiredis.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-950) · [hiredis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88032263b64c4a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:324 (hiredis: redisSetTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18390)

  **Форма вызова [`redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L18390):**

  ```lm2
  db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
  ```

  **Реализация C:** [net.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-375)

  Источник: [net.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18383)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f8b85a8c33b2c87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17527)

  Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

  **Форма вызова [`redisConnect`](../../docs/core_catalog/bindings/db.lm2#L17527):**

  ```lm2
  db\redis\hiredis\redisConnect(input_ip input_port)
  ```

  **Реализация C:** [hiredis.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-885)

  Источник: [hiredis.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-882) · [hiredis.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-300) · [Адаптер LMX: db.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f369f836396b201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:300 (hiredis: redisConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-300) · [Адаптер LMX: db.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17567)

  **Форма вызова [`redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17567):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [hiredis.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-905)

  Источник: [hiredis.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-303) · [Адаптер LMX: db.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8056b9b91dddc767).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:303 (hiredis: redisConnectBindNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-303) · [Адаптер LMX: db.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17574)

  **Форма вызова [`redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L17574):**

  ```lm2
  db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
  ```

  **Реализация C:** [hiredis.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-914)

  Источник: [hiredis.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-305) · [Адаптер LMX: db.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_99d77ffa2485b14b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:305 (hiredis: redisConnectBindNonBlockWithReuse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-305) · [Адаптер LMX: db.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19243)

  **Форма вызова [`redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19243):**

  ```lm2
  db\redis\hiredis\redisConnectFd(input_fd)
  ```

  **Реализация C:** [hiredis.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-943)

  Источник: [hiredis.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-310) · [Адаптер LMX: db.lm2:19238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_94582831454d18d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:310 (hiredis: redisConnectFd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-310) · [Адаптер LMX: db.lm2:19238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19238)

- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17533)

  **Форма вызова [`redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L17533):**

  ```lm2
  db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
  ```

  **Реализация C:** [hiredis.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-898)

  Источник: [hiredis.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-302) · [Адаптер LMX: db.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2df90ea392573b13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:302 (hiredis: redisConnectNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-302) · [Адаптер LMX: db.lm2:17518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16945)

  **Форма вызова [`redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L16945):**

  ```lm2
  db\redis\hiredis\redisConnectUnix(input_path)
  ```

  **Реализация C:** [hiredis.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-923)

  Источник: [hiredis.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-307) · [Адаптер LMX: db.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7eb0d7c9a7b51076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:307 (hiredis: redisConnectUnix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-307) · [Адаптер LMX: db.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L16950)

  **Форма вызова [`redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L16950):**

  ```lm2
  db\redis\hiredis\redisConnectUnixNonBlock(input_path)
  ```

  **Реализация C:** [hiredis.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-936)

  Источник: [hiredis.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9e08f133778f5b47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:309 (hiredis: redisConnectUnixNonBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19721)

  **Фрагмент исходного примера:**

  ```c
  REDIS_OPTIONS_SET_PRIVDATA(&o, &invalidations, privdata_dtor);

  /* Set our custom PUSH message handler */
  o.push_cb = pushReplyHandler;

  c = redisConnectWithOptions(&o);
  if (c == NULL || c->err)
      panicAbort("Connection error:  %s", c ? c->errstr : "OOM");

  /* Enable RESP3 and turn on client tracking */
  enableClientTracking(c);

  /* Set some keys and then read them back.  Once we do that, Redis will deliver
  ```

  Используйте отдельный Redis 6 или новее с RESP3 без обязательных TLS и авторизации. Пример изменяет ключи `key:*`. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L19721):**

  ```lm2
  db\redis\hiredis\redisConnectWithOptions(input_options)
  ```

  **Реализация C:** [hiredis.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-815)

  Источник: [hiredis.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:19715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19715) · [example-push.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-push.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_56cc03626d7bd5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:299 (hiredis: redisConnectWithOptions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:19715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19715)

- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18464)

  Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

  **Форма вызова [`redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L18464):**

  ```lm2
  db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
  ```

  **Реализация C:** [ssl.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-499)

  Источник: [hiredis_ssl.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-171) · [Адаптер LMX: db.lm2:18456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18456) · [hiredis_ssl.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-175) · [Адаптер LMX: db.lm2:18456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18456)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_881242c51dc4465a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18429)

  Запустите SSL на существующем redisContext.

  **Форма вызова [`redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L18429):**

  ```lm2
  db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это похоже на redisInitiateSSL(), но не требует, чтобы вызывающая сторона напрямую взаимодействовала с OpenSSL, а вместо этого использует redisSSLContext, ранее созданный с помощью redisCreateSSLContext().

  Обертка redisSSLConnect() для пользователей, которые используют redisSSLContext и не управляют собственными object SSL.

  </details>

  **Реализация C:** [ssl.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-508)

  Источник: [ssl.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-503) · [hiredis_ssl.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:18420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18420)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bbf6dab8cef20c5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L19869)

  Восстановите данный context, используя сохраненную информацию.

  **Форма вызова [`redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L19869):**

  ```lm2
  db\redis\hiredis\redisReconnect(input_c)
  ```

  <a id="worked-capi_44152a5735857fa5"></a>
  **Пример на LMX · `redisReconnect`**

  Сверим ответ `redisReconnect` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\redis\hiredis\redisReconnect(c)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом повторно используются те же параметры подключения, что и при первоначальном подключении.
  хост, IP (или путь), timeout и адрес привязки используются повторно, flag используются без изменений из существующего context.

  Возвращает REDIS_OK при успешном подключении или REDIS_ERR в противном случае.

  </details>

  **Реализация C:** [hiredis.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-771)

  Источник: [hiredis.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-312) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845) · [hiredis.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-321) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44152a5735857fa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:321 (hiredis: redisReconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-321) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18232)

  **Форма вызова [`redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L18232):**

  ```lm2
  db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
  ```

  **Реализация C:** [net.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-701)

  Источник: [net.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:18219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18219)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3ce92b3f6ff183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18214)

  **Форма вызова [`redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L18214):**

  ```lm2
  db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
  ```

  **Реализация C:** [net.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-696)

  Источник: [net.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:18203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18203)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_755dc136337c847d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18246)

  **Форма вызова [`redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L18246):**

  ```lm2
  db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
  ```

  **Реализация C:** [net.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-707)

  Источник: [net.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:18237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c80eaa03ef3b2bda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17395)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

  **Форма вызова [`redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L17395):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cacert_filename — это необязательное имя файла сертификата/пакета CA, который необходимо загрузить и использовать для проверки.

  capath — это необязательный путь к каталогу, в котором файлы доверенных сертификатов CA хранятся в structure, совместимой с OpenSSL.

  cert_filename и private_key_filename — это необязательные имена сертификата на стороне клиента и файлов private key, которые используются для аутентификации. Их необходимо либо указать, либо опустить.

  server_name является необязательным и будет использоваться в качестве указания имени сервера (SNI) TLS extension. Обратите внимание, что он не сопоставляется с сертификатом, который представляет одноранговый узел: чтобы привязать соединение к определенному идентификатору однорангового узла, используйте redisCreateSSLContextWithOptions() с опцией verify_name.

  Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат инициализации context NULL).

  redisSSLContext helper.

  </details>

  **Реализация C:** [ssl.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-251)

  Источник: [ssl.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-247) · [hiredis_ssl.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:17379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17379)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_128bca8e69906960).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18524)

  Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

  **Форма вызова [`redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L18524):**

  ```lm2
  db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  options содержит structure используемых опций SSL.

  Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат NULL).

  </details>

  **Реализация C:** [ssl.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-312)

  Источник: [hiredis_ssl.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:18514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18514) · [hiredis_ssl.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:18514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18514)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45a93c32c3d73347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L19956)

  Освободите ранее созданный context OpenSSL.

  **Форма вызова [`redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L19956):**

  ```lm2
  db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
  ```

  **Реализация C:** [ssl.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-228)

  Источник: [hiredis_ssl.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:19950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19950) · [hiredis_ssl.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:19950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19950)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fbc98851836ec6dd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19122)

  Вспомогательная function для инициализации библиотеки OpenSSL.

  **Форма вызова [`redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19122):**

  ```lm2
  db\redis\hiredis\redisInitOpenSSL()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  OpenSSL требует однократной инициализации, прежде чем его можно будет использовать. Вызывающая сторона должна вызывать эту function только один раз и только в том случае, если OpenSSL не инициализирован напрямую где-либо еще.

  </details>

  **Реализация C:** [ssl.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-188)

  Источник: [hiredis_ssl.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116) · [hiredis_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5b6ff81e5e32a64c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19334)

  Возвращает сообщение об ошибке, соответствующее указанному error code.

  **Форма вызова [`redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19334):**

  ```lm2
  db\redis\hiredis\redisSSLContextGetError(input_error)
  ```

  <a id="worked-capi_568167b3f322b8d6"></a>
  **Пример на LMX · `redisSSLContextGetError`**

  Сохраним адрес, возвращённый `redisSSLContextGetError`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := db\redis\hiredis\redisSSLContextGetError(givenError)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  redisSSLContext Уничтожение вспомогательного context.

  </details>

  **Реализация C:** [ssl.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-202)

  Источник: [ssl.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-198) · [hiredis_ssl.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:19328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19328)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_568167b3f322b8d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17353)

  **Форма вызова [`win32_bind`](../../docs/core_catalog/bindings/db.lm2#L17353):**

  ```lm2
  db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
  ```

  **Реализация C:** [sockcompat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-171)

  Источник: [sockcompat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:17344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17344)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d8ac9ee770ed0bec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17360)

  **Форма вызова [`win32_connect`](../../docs/core_catalog/bindings/db.lm2#L17360):**

  ```lm2
  db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
  ```

  **Реализация C:** [sockcompat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-177)

  Источник: [sockcompat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:17344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17344)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e6b308cc80313b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_17e4234e0279bd7a)

  **Форма вызова `redisAppendCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1160)

  Источник: [hiredis.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-347) · [Описание LMX: databases_hiredis.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_17e4234e0279bd7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:347 (hiredis: redisAppendCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-347) · [Описание LMX: databases_hiredis.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-314)

- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18349)

  **Форма вызова [`redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18349):**

  ```lm2
  db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1170)

  Источник: [hiredis.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:18338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_61a4b4b1d14d8b7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:348 (hiredis: redisAppendCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:18338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18338)

- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18262)

  Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18262):**

  ```lm2
  db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
  ```

  **Реализация C:** [hiredis.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1129)

  Источник: [hiredis.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:18251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251) · [hiredis.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:18251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22ad5640fbe781bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:342 (hiredis: redisAppendFormattedCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:18251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251)

- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_0b1ee0ce1c286c18)

  **Форма вызова `redisAsyncCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
      }

      redisPollAttach(c);
      redisAsyncSetConnectCallback(c,connectCallback);
      redisAsyncSetDisconnectCallback(c,disconnectCallback);
      redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
      redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
      while (!exit_loop)
      {
          redisPollTick(c, 0.1);
      }
      return 0;
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Реализация C:** [async.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-985)

  Источник: [async.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-144) · [Описание LMX: databases_hiredis.lmx:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-317) · [example-poll.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b1ee0ce1c286c18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:144 (hiredis: redisAsyncCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-144) · [Описание LMX: databases_hiredis.lmx:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-317)

- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18113)

  **Форма вызова [`redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18113):**

  ```lm2
  db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [async.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-994)

  Источник: [async.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18098)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a431c12dac94a1fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:145 (hiredis: redisAsyncCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18098)

- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18073)

  **Форма вызова [`redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L18073):**

  ```lm2
  db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
  ```

  **Реализация C:** [async.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1006)

  Источник: [async.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18060)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ebf5fb4dd47db3ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:146 (hiredis: redisAsyncFormattedCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18060)

- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_180454d543fad9c2)

  **Форма вызова `redisCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
      }
      exit(1);
  }

  /* PING server */
  reply = redisCommand(c,"PING");
  printf("PING: %s\n", reply->str);
  freeReplyObject(reply);

  /* Set a key */
  reply = redisCommand(c,"SET %s %s", "foo", "hello world");
  printf("SET: %s\n", reply->str);
  freeReplyObject(reply);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Реализация C:** [hiredis.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1217)

  Источник: [hiredis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-356) · [Описание LMX: databases_hiredis.lmx:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-343) · [example.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_180454d543fad9c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:356 (hiredis: redisCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-356) · [Описание LMX: databases_hiredis.lmx:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-343)

- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18364)

  **Фрагмент исходного примера:**

  ```c
  }

  /* Execute the command using redisCommandArgv.  We're sending the arguments with
   * two explicit arrays.  One for each argument's string, and the other for its
   * length. */
  reply = redisCommandArgv(c, n + 2, (const char **)argv, (const size_t*)argvlen);

  if (reply == NULL || c->err) {
      fprintf(stderr, "Error:  Couldn't execute redisCommandArgv\n");
      exit(1);
  }

  if (reply->type == REDIS_REPLY_INTEGER) {
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18364):**

  ```lm2
  db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1225)

  Источник: [hiredis.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:18353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18353) · [example.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b917bba49abc7171).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:357 (hiredis: redisCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:18353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18353)

- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_2d3cb82f2fc80432)

  **Форма вызова `redisFormatCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [hiredis.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-572)

  Источник: [hiredis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-141) · [Описание LMX: databases_hiredis.lmx:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2d3cb82f2fc80432).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:141 (hiredis: redisFormatCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-141) · [Описание LMX: databases_hiredis.lmx:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-367)

- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18558)

  Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18558):**

  ```lm2
  db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-649)

  Источник: [hiredis.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-644) · [hiredis.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:18544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18544)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b605fa0d5546549d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:142 (hiredis: redisFormatCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:18544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18544)

- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18634)

  Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

  **Форма вызова [`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L18634):**

  ```lm2
  db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
  ```

  **Реализация C:** [hiredis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-593)

  Источник: [hiredis.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-587) · [hiredis.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18620)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:143 (hiredis: redisFormatSdsCommandArgv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18620)

- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L19699)

  **Форма вызова [`redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L19699):**

  ```lm2
  db\redis\hiredis\redisFreeCommand(input_cmd)
  ```

  **Реализация C:** [hiredis.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-687)

  Источник: [hiredis.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2f2e9b9f58f0ccdd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:144 (hiredis: redisFreeCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19695)

- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20019)

  **Форма вызова [`redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L20019):**

  ```lm2
  db\redis\hiredis\redisFreeSdsCommand(input_cmd)
  ```

  <a id="worked-capi_4b805eb7ae50ca2a"></a>
  **Пример на LMX · `redisFreeSdsCommand`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      db\redis\hiredis\redisFreeSdsCommand(cmd)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `redisFreeSdsCommand`.

  **Реализация C:** [hiredis.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-640)

  Источник: [hiredis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:20015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20015)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4b805eb7ae50ca2a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:145 (hiredis: redisFreeSdsCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:20015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20015)

- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18277)

  Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

  **Форма вызова [`redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L18277):**

  ```lm2
  db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1138)

  Источник: [hiredis.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-344) · [Адаптер LMX: db.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267) · [hiredis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dbfbe2817adb86ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:346 (hiredis: redisvAppendCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267)

- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18093)

  Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

  **Форма вызова [`redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L18093):**

  ```lm2
  db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
  ```

  **Реализация C:** [async.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-970)

  Источник: [async.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078) · [async.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22af62533c2900ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:143 (hiredis: redisvAsyncCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078)

- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18294)

  Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

  **Форма вызова [`redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L18294):**

  ```lm2
  db\redis\hiredis\redisvCommand(input_c input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1211)

  Источник: [hiredis.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-350) · [Адаптер LMX: db.lm2:18281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281) · [hiredis.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:18281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7574b3cb7b6069d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:355 (hiredis: redisvCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:18281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281)

- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18539)

  function форматирования команды согласно протоколу.

  **Форма вызова [`redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L18539):**

  ```lm2
  db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
  ```

  **Реализация C:** [hiredis.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-323)

  Источник: [hiredis.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:18529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529) · [hiredis.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a0bf8e8a4c09416).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:140 (hiredis: redisvFormatCommand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529)

<a id="example-capi_4a84191e1a0e863d"></a>
### Пример на LMX · `redisFormatSdsCommandArgv`

Подготовим команду Redis из одного слова `PING`. В `words` лежит указатель на строку, в `lengths` — число 4. Для результата выделим место под пустой указатель.

```lm2
PingLength:
    @db\redis\hiredis\sds: command
    const: @@char: words
    const: @size_t: lengths
    return: longlong
    run:
        int: count := 1
        return: db\redis\hiredis\redisFormatSdsCommandArgv(command count words lengths)
```

Команда с полями длины и переносами строк занимает 14 байтов. После использования освободите строку через `redisFreeSdsCommand`.

[`redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4a84191e1a0e863d) · [Исходные данные](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/databases_hiredis.help.lm2#L87)

**Практические примеры**

- [Разобрать ответ Redis по частям](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#scenario-more_data_hiredis_resp)

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19040)

  **Форма вызова [`ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19040):**

  ```lm2
  db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3265) · [Адаптер LMX: db.lm2:19031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19031)

  Источник: [ffc.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-211) · [Адаптер LMX: db.lm2:19031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19031)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_40b401407505a808).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19056)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19056):**

  ```lm2
  db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3269) · [Адаптер LMX: db.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045)

  Источник: [ffc.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-206) · [Адаптер LMX: db.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045) · [ffc.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-210) · [Адаптер LMX: db.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1d9bc786dd3ccf3f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19085)

  **Форма вызова [`ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19085):**

  ```lm2
  db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3288) · [Адаптер LMX: db.lm2:19076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19076)

  Источник: [ffc.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:19076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19076)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1f91e9b907ca0bc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19071)

  Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19071):**

  ```lm2
  db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3292) · [Адаптер LMX: db.lm2:19060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060)

  Источник: [ffc.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:19060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060) · [ffc.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:19060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_51d67e7a15bf968f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L18978)

  **Форма вызова [`ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L18978):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3315) · [Адаптер LMX: db.lm2:18967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18967)

  Источник: [ffc.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:18967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18967)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c414a583cbf0fbd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L18915)

  **Форма вызова [`ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L18915):**

  ```lm2
  db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3346) · [Адаптер LMX: db.lm2:18904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18904)

  Источник: [ffc.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:18904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18904)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_486ca6eb613bbb8b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L18994)

  **Форма вызова [`ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L18994):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3301) · [Адаптер LMX: db.lm2:18983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18983)

  Источник: [ffc.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-266) · [Адаптер LMX: db.lm2:18983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18983)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44a0be4da138442c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L18932)

  Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

  **Форма вызова [`ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L18932):**

  ```lm2
  db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3330) · [Адаптер LMX: db.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919)

  Источник: [ffc.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919) · [ffc.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-275) · [Адаптер LMX: db.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_155d64650e0de4f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17459)

  **Форма вызова [`ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L17459):**

  ```lm2
  db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
  ```

  <a id="worked-capi_2ad69eaf16e0f6e6"></a>
  **Пример на LMX · `ffc_parse_json_number`**

  Соберём входные данные для `ffc_parse_json_number` в одном описании метода.

  ```lm2
  ReadFfcParseJsonNumber:
      const: @char: start
      const: @char: end
      @db\redis\hiredis\ffc_json_number: givenOut
      return: db\redis\hiredis\ffc_result
      run:
          return: db\redis\hiredis\ffc_parse_json_number(start end givenOut)
  ```

  При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ffc.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3363) · [Адаптер LMX: db.lm2:17450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17450)

  Источник: [ffc.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-304) · [Адаптер LMX: db.lm2:17450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17450)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2ad69eaf16e0f6e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19113)

  раздел: разбор

  **Форма вызова [`ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19113):**

  ```lm2
  db\redis\hiredis\ffc_parse_options_default()
  ```

  **Реализация в заголовке:** [ffc.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1226) · [Адаптер LMX: db.lm2:19107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107)

  Источник: [ffc.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1224) · [Адаптер LMX: db.lm2:19107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107) · [ffc.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-185) · [Адаптер LMX: db.lm2:19107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47c6178c8c2bca40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19010)

  **Форма вызова [`ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19010):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3322) · [Адаптер LMX: db.lm2:18999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18999)

  Источник: [ffc.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:18999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18999)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d416b928c9cdea1d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L18947)

  **Форма вызова [`ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L18947):**

  ```lm2
  db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3354) · [Адаптер LMX: db.lm2:18936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18936)

  Источник: [ffc.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:18936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18936)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_184dd47bcb413711).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19026)

  **Форма вызова [`ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19026):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
  ```

  **Реализация в заголовке:** [ffc.h:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3308) · [Адаптер LMX: db.lm2:19015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19015)

  Источник: [ffc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:19015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19015)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_014edf9043f2ce65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L18962)

  **Форма вызова [`ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L18962):**

  ```lm2
  db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
  ```

  **Реализация в заголовке:** [ffc.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3338) · [Адаптер LMX: db.lm2:18951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18951)

  Источник: [ffc.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:18951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18951)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_88b5858c0731f8fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19136)

  **Форма вызова [`redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19136):**

  ```lm2
  db\redis\hiredis\redisReaderCreate()
  ```

  **Реализация C:** [hiredis.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-707)

  Источник: [hiredis.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19131)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_24f2ad1183e3ec27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:134 (hiredis: redisReaderCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19131)

- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L19945)

  Публичный API для анализатора протокола.

  **Форма вызова [`redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L19945):**

  ```lm2
  db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
  ```

  <a id="worked-capi_b43120338b695dd9"></a>
  **Пример на LMX · `redisReaderCreateWithFunctions`**

  Сохраним адрес, возвращённый `redisReaderCreateWithFunctions`, и проверим его перед обращением к данным.

  ```lm2
  @db\redis\hiredis\redisReader: address := db\redis\hiredis\redisReaderCreateWithFunctions(fn)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [read.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-736)

  Источник: [read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:19939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19939) · [read.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:19939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19939)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b43120338b695dd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18497)

  **Форма вызова [`redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L18497):**

  ```lm2
  db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
  ```

  **Реализация C:** [read.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-789)

  Источник: [read.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:18488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18488)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c5165d3c00919540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

  <a id="scenario-more_data_hiredis_resp"></a>
  **Разобрать ответ Redis по частям**

  Передадим парсеру RESP, протокола Redis, массив со строкой name и числом 42. Разделим вход посреди последнего числа: до получения остатка законченного ответа ещё нет.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/databases_hiredis.lm2"

  HiredisResp:
      return: int
      run:
          @db\redis\hiredis\redisReader: reader := db\redis\redisReaderCreate()
          @: decoded := 0
          Standard\assert(reader != 0)
          Standard\assert(db\redis\redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) = HiredisNative\REDIS_OK())
          Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded = 0)
          Standard\assert(db\redis\redisReaderFeed(reader, "2\r\n", 3) = HiredisNative\REDIS_OK())
          Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded != 0)
          @HiredisNative\Reply: reply := (cast: (@HiredisNative\Reply) decoded)
          Standard\assert(reply\type = HiredisNative\REDIS_REPLY_ARRAY() && reply\elements = 2)
          Standard\assert(reply\element[0]\type = HiredisNative\REDIS_REPLY_STRING() && Standard\strcmp(reply\element[0]\str, "name") = 0)
          Standard\assert(reply\element[1]\type = HiredisNative\REDIS_REPLY_INTEGER() && reply\element[1]\integer = 42)
          db\redis\freeReplyObject(reply)
          db\redis\redisReaderFree(reader)
          Standard\puts("RESP reply: name, 42")
          return: 0
  ```

  После второй части получаем массив из двух элементов и проверяем их типы и значения. Освобождение ответа рекурсивно удаляет его элементы; затем освобождаем парсер.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.lm3&lang=ru&ref=main#line-1)

- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L19934)

  **Форма вызова [`redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L19934):**

  ```lm2
  db\redis\hiredis\redisReaderFree(input_r)
  ```

  **Реализация C:** [read.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-769)

  Источник: [read.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19930)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4d82c0eef00b0154).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18509)

  **Форма вызова [`redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L18509):**

  ```lm2
  db\redis\hiredis\redisReaderGetReply(input_r input_reply)
  ```

  **Реализация C:** [read.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-820)

  Источник: [read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18502)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_79e1f0601dcfe170).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19621)

  function освобождения object ответа Hiredis возвращается по умолчанию.

  **Фрагмент исходного примера:**

  ```c

  if (reply->type == REDIS_REPLY_INTEGER) {
      printf("%s reply: %lld\n", argv[0], reply->integer);
  }

  freeReplyObject(reply);

  /* Clean up */
  for (size_t i = 2; i < (n + 2); i++) {
      free(argv[i]);
  }

  free(argv);
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L19621):**

  ```lm2
  db\redis\hiredis\freeReplyObject(input_reply)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободить object ответа

  </details>

  **Реализация C:** [hiredis.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-91)

  Источник: [hiredis.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-90) · [hiredis.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_622ed1acc07f52ac).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:137 (hiredis: freeReplyObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)

- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19394)

  **Форма вызова [`redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L19394):**

  ```lm2
  db\redis\hiredis\redisAeAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ae.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7662d148aeb4ac9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19409)

  **Форма вызова [`redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L19409):**

  ```lm2
  db\redis\hiredis\redisAeDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ae.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ab61925b09a6219d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17870)

  **Форма вызова [`redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17870):**

  ```lm2
  db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:17860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

  Источник: [ae.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:17860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7475fa512fa446ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L19820)

  Обрабатывать события чтения/записи.

  **Форма вызова [`redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L19820):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleRead(input_ac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать, когда socket доступен для чтения.
  Он обрабатывает все ответы, которые можно прочитать, и выполняет их callback.

  </details>

  **Реализация C:** [async.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-724)

  Источник: [async.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-721) · [async.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3ec6cf1138b5bda5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:135 (hiredis: redisAsyncHandleRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L19835)

  **Форма вызова [`redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L19835):**

  ```lm2
  db\redis\hiredis\redisAsyncRead(input_ac)
  ```

  **Реализация C:** [async.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-709)

  Источник: [async.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e069a9fa84543ce1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:138 (hiredis: redisAsyncRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L19852)

  Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

  **Форма вызова [`redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L19852):**

  ```lm2
  db\redis\hiredis\redisBufferRead(input_c)
  ```

  <a id="worked-capi_0105c75108213bcd"></a>
  **Пример на LMX · `redisBufferRead`**

  Сверим ответ `redisBufferRead` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\redis\hiredis\redisBufferRead(c)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова этой function вы можете использовать redisGetReplyFromReader, чтобы узнать, доступен ли ответ.

  </details>

  **Реализация C:** [hiredis.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-983)

  Источник: [hiredis.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-978) · [hiredis.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0105c75108213bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:330 (hiredis: redisBufferRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18444)

  В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

  **Форма вызова [`redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L18444):**

  ```lm2
  db\redis\hiredis\redisGetReply(input_c input_reply)
  ```

  **Реализация C:** [hiredis.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1073)

  Источник: [hiredis.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:18434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434) · [hiredis.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-337) · [Адаптер LMX: db.lm2:18434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f7ac7d2f306ce3e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:337 (hiredis: redisGetReply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-337) · [Адаптер LMX: db.lm2:18434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)

- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18451)

  Получите ответ от нашего читателя или укажите ошибку в context.

  **Форма вызова [`redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L18451):**

  ```lm2
  db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
  ```

  **Реализация C:** [hiredis.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1052)

  Источник: [hiredis.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1051) · [hiredis.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-338) · [Адаптер LMX: db.lm2:18434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa0c23fefdb1d5e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:338 (hiredis: redisGetReplyFromReader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-338) · [Адаптер LMX: db.lm2:18434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)

- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19419)

  **Форма вызова [`redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L19419):**

  ```lm2
  db\redis\hiredis\redisIvykisAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ivykis.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6d2b8c8fc8f22c10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19434)

  **Форма вызова [`redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L19434):**

  ```lm2
  db\redis\hiredis\redisIvykisDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ivykis.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f15ba7c54ba3f3dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19353)

  **Форма вызова [`redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19353):**

  ```lm2
  db\redis\hiredis\redisIvykisReadEvent(input_arg)
  ```

  **Реализация в заголовке:** [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [Адаптер LMX: db.lm2:19349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

  Источник: [ivykis.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [Адаптер LMX: db.lm2:19349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dc3a8b21b9b1293c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19444)

  **Форма вызова [`redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L19444):**

  ```lm2
  db\redis\hiredis\redisLibevAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_02a4049c28ffb981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19459)

  **Форма вызова [`redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L19459):**

  ```lm2
  db\redis\hiredis\redisLibevDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc3a4bc04700f739).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17705)

  **Форма вызова [`redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17705):**

  ```lm2
  db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
  ```

  **Реализация в заголовке:** [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:17699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

  Источник: [libev.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:17699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8556d3d5c1bc4691).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19474)

  **Форма вызова [`redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19474):**

  ```lm2
  db\redis\hiredis\redisLibeventAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libevent.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5c09ff19cea7bfc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19489)

  **Форма вызова [`redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19489):**

  ```lm2
  db\redis\hiredis\redisLibeventDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bfd091d35727bf0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19499)

  **Форма вызова [`redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19499):**

  ```lm2
  db\redis\hiredis\redisLibhvAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libhv.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0fa11ede812434e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19514)

  **Форма вызова [`redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19514):**

  ```lm2
  db\redis\hiredis\redisLibhvDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libhv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7422f34038b6941d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19629)

  **Форма вызова [`redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L19629):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  Источник: [libsdevent.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_39983d8dd78b434c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19644)

  **Форма вызова [`redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L19644):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  Источник: [libsdevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc13878078c43c12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19524)

  **Форма вызова [`redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L19524):**

  ```lm2
  db\redis\hiredis\redisLibuvAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libuv.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_11147d9c163b7a08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19539)

  **Форма вызова [`redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L19539):**

  ```lm2
  db\redis\hiredis\redisLibuvDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libuv.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_19d5e8b55e0611ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19549)

  **Форма вызова [`redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L19549):**

  ```lm2
  db\redis\hiredis\redisMacOSAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [macosx.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93e33681b3af9750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19564)

  **Форма вызова [`redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L19564):**

  ```lm2
  db\redis\hiredis\redisMacOSDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [macosx.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c0622d992e302e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19574)

  **Форма вызова [`redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L19574):**

  ```lm2
  db\redis\hiredis\redisModuleAddRead(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ad03d3962b1d439).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19589)

  **Форма вызова [`redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L19589):**

  ```lm2
  db\redis\hiredis\redisModuleDelRead(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058c456774b376fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17687)

  **Форма вызова [`redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L17687):**

  ```lm2
  db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:17679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

  Источник: [redismoduleapi.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:17679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a2392adc836261a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18378)

  **Форма вызова [`redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L18378):**

  ```lm2
  db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
  ```

  **Реализация C:** [net.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-83)

  Источник: [net.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:18369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18369)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_596f8725306fd670).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19366)

  **Форма вызова [`redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L19366):**

  ```lm2
  db\redis\hiredis\redisPollAddRead(input_data)
  ```

  **Реализация в заголовке:** [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  Источник: [poll.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_43dd209abb78b890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19381)

  **Форма вызова [`redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L19381):**

  ```lm2
  db\redis\hiredis\redisPollDelRead(input_data)
  ```

  **Реализация в заголовке:** [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  Источник: [poll.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9a7aa526e2cc8594).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17144)

  **Форма вызова [`redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L17144):**

  ```lm2
  db\redis\hiredis\redis_source_add_read(input_data)
  ```

  **Реализация в заголовке:** [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  Источник: [glib.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e21ced71d3f77542).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17159)

  **Форма вызова [`redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L17159):**

  ```lm2
  db\redis\hiredis\redis_source_del_read(input_data)
  ```

  **Реализация в заголовке:** [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  Источник: [glib.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_41b5d1a93d1a3243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L19985)

  **Форма вызова [`on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L19985):**

  ```lm2
  db\redis\hiredis\on_handle_close(input_handle)
  ```

  **Реализация в заголовке:** [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

  Источник: [libuv.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7fd1700a46455e14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17878)

  **Форма вызова [`redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17878):**

  ```lm2
  db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:17860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

  Источник: [ae.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:17860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5638c67dfc8c135e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L19814)

  Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

  **Форма вызова [`redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L19814):**

  ```lm2
  db\redis\hiredis\redisAsyncFree(input_ac)
  ```

  **Реализация C:** [async.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-415)

  Источник: [async.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-411) · [async.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_90ab66d82a8938c0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:132 (hiredis: redisAsyncFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L19830)

  **Форма вызова [`redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L19830):**

  ```lm2
  db\redis\hiredis\redisAsyncHandleWrite(input_ac)
  ```

  **Реализация C:** [async.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-759)

  Источник: [async.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d0b3b4254736f724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:136 (hiredis: redisAsyncHandleWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18055)

  **Форма вызова [`redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18055):**

  ```lm2
  db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
  ```

  **Реализация C:** [async.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1011)

  Источник: [async.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:18048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18048)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a64d0373cb5c13d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:129 (hiredis: redisAsyncSetPushCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:18048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18048)

- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L19840)

  **Форма вызова [`redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L19840):**

  ```lm2
  db\redis\hiredis\redisAsyncWrite(input_ac)
  ```

  **Реализация C:** [async.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-741)

  Источник: [async.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a69c5aa3d3c638dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:139 (hiredis: redisAsyncWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19358)

  **Форма вызова [`redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19358):**

  ```lm2
  db\redis\hiredis\redisIvykisWriteEvent(input_arg)
  ```

  **Реализация в заголовке:** [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:19349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

  Источник: [ivykis.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:19349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_930d0977ca12c002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17711)

  **Форма вызова [`redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17711):**

  ```lm2
  db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
  ```

  **Реализация в заголовке:** [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:17699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

  Источник: [libev.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:17699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cd6cf4616ddb9db4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19479)

  **Форма вызова [`redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19479):**

  ```lm2
  db\redis\hiredis\redisLibeventAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libevent.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_af62d21f7f06c418).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18161)

  **Форма вызова [`redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18161):**

  ```lm2
  db\redis\hiredis\redisLibeventAttach(input_ac input_base)
  ```

  **Реализация в заголовке:** [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18154)

  Источник: [libevent.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c6e4e6e5477893e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19484)

  **Форма вызова [`redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19484):**

  ```lm2
  db\redis\hiredis\redisLibeventCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c42ca7051f0207bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19494)

  **Форма вызова [`redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19494):**

  ```lm2
  db\redis\hiredis\redisLibeventDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libevent.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_acc6f5d049aaac6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19915)

  **Форма вызова [`redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19915):**

  ```lm2
  db\redis\hiredis\redisLibeventDestroy(input_e)
  ```

  **Реализация в заголовке:** [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19910)

  Источник: [libevent.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19910)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7ee98ea449cf96e8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L17662)

  **Форма вызова [`redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L17662):**

  ```lm2
  db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
  ```

  **Реализация в заголовке:** [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17654)

  Источник: [libevent.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17654)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6831c51d87ce20ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L17775)

  **Форма вызова [`redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L17775):**

  ```lm2
  db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
  ```

  **Реализация в заголовке:** [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17767)

  Источник: [libevent.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17767)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f5c3504e33072eee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L19750)

  **Форма вызова [`redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L19750):**

  ```lm2
  db\redis\hiredis\redisLibhvHandleEvents(input_io)
  ```

  **Реализация в заголовке:** [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [Адаптер LMX: db.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19746)

  Источник: [libhv.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [Адаптер LMX: db.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19746)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a68bcc66ed08af3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19634)

  **Форма вызова [`redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19634):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  Источник: [libsdevent.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_757142c2eface892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18173)

  **Форма вызова [`redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L18173):**

  ```lm2
  db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
  ```

  **Реализация в заголовке:** [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:18166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18166)

  Источник: [libsdevent.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:18166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18166)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0213ccb5fa33199a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19639)

  **Форма вызова [`redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L19639):**

  ```lm2
  db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  Источник: [libsdevent.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7ce0a505eccb1aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19649)

  **Форма вызова [`redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19649):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  Источник: [libsdevent.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bf028fa7dbefae66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19925)

  **Форма вызова [`redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L19925):**

  ```lm2
  db\redis\hiredis\redisLibsdeventDestroy(input_e)
  ```

  **Реализация в заголовке:** [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19920)

  Источник: [libsdevent.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19920)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3eee01950962774b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18589)

  **Форма вызова [`redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18589):**

  ```lm2
  db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
  ```

  **Реализация в заголовке:** [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:18578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18578)

  Источник: [libsdevent.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:18578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18578)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_47223b057b754518).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L18678)

  **Форма вызова [`redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L18678):**

  ```lm2
  db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
  ```

  **Реализация в заголовке:** [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18670)

  Источник: [libuv.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_afd9b90c2c11f934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17255)

  **Форма вызова [`redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L17255):**

  ```lm2
  db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
  ```

  **Реализация в заголовке:** [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17243)

  Источник: [macosx.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17243)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ba029d60e4b996f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17694)

  **Форма вызова [`redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L17694):**

  ```lm2
  db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:17679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

  Источник: [redismoduleapi.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:17679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1bceb9a0ad00e5ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19371)

  **Форма вызова [`redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19371):**

  ```lm2
  db\redis\hiredis\redisPollAddWrite(input_data)
  ```

  **Реализация в заголовке:** [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  Источник: [poll.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8ee4f1a9f53c0f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L19785)

  **Фрагмент исходного примера:**

  ```c
      /* Let *c leak for now... */
      printf("Error: %s\n", c->errstr);
      return 1;
  }

  redisPollAttach(c);
  redisAsyncSetConnectCallback(c,connectCallback);
  redisAsyncSetDisconnectCallback(c,disconnectCallback);
  redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
  redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
  while (!exit_loop)
  {
      redisPollTick(c, 0.1);
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L19785):**

  ```lm2
  db\redis\hiredis\redisPollAttach(input_ac)
  ```

  **Реализация в заголовке:** [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:19775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

  Источник: [poll.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:19775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775) · [example-poll.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_da040babca26d447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19376)

  **Форма вызова [`redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L19376):**

  ```lm2
  db\redis\hiredis\redisPollCleanup(input_data)
  ```

  **Реализация в заголовке:** [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  Источник: [poll.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e473b63e32f63b44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19386)

  **Форма вызова [`redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19386):**

  ```lm2
  db\redis\hiredis\redisPollDelWrite(input_data)
  ```

  **Реализация в заголовке:** [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  Источник: [poll.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4470f35adac0394).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19104)

  **Форма вызова [`redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19104):**

  ```lm2
  db\redis\hiredis\redisPollGetNow()
  ```

  <a id="worked-capi_747b5fe698787578"></a>
  **Пример на LMX · `redisPollGetNow`**

  Измерим отклонение результата `redisPollGetNow` от опорного значения `reference`.

  ```lm2
  double: observed := db\redis\hiredis\redisPollGetNow()
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19099)

  Источник: [poll.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19099)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_747b5fe698787578).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L17805)

  **Форма вызова [`redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L17805):**

  ```lm2
  db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
  ```

  **Реализация в заголовке:** [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:17798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17798)

  Источник: [poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:17798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2bfe5df84cc577d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18018)

  Опрос io, обработка любых ожидающих callback. argument timeout может быть положительным для ожидания максимального заданного времени для IO, нулевым для опроса или отрицательным для бесконечного ожидания.

  **Фрагмент исходного примера:**

  ```c
      redisAsyncSetDisconnectCallback(c,disconnectCallback);
      redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
      redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
      while (!exit_loop)
      {
          redisPollTick(c, 0.1);
      }
      return 0;
  }
  ```

  Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18018):**

  ```lm2
  db\redis\hiredis\redisPollTick(input_ac input_timeout)
  ```

  **Реализация в заголовке:** [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009)

  Источник: [poll.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009) · [poll.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84c7c7d74a5b2376).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L19976)

  **Форма вызова [`redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L19976):**

  ```lm2
  db\redis\hiredis\redisPollTimevalToDouble(input_tv)
  ```

  **Реализация в заголовке:** [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:19970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19970)

  Источник: [poll.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:19970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19970)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8e22746b40b4a3f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18415)

  Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

  **Форма вызова [`redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L18415):**

  ```lm2
  db\redis\hiredis\redisSetPushCallback(input_c input_fn)
  ```

  **Реализация C:** [hiredis.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-972)

  Источник: [hiredis.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-971) · [hiredis.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:18407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18407)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_689f3fd55904c3b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:323 (hiredis: redisSetPushCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:18407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18407)

- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L18665)

  **Форма вызова [`win32_poll`](../../docs/core_catalog/bindings/db.lm2#L18665):**

  ```lm2
  db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
  ```

  **Реализация C:** [sockcompat.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-258)

  Источник: [sockcompat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18656)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0ef10083ac492e03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20041)

  Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

  **Форма вызова [`sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L20041):**

  ```lm2
  db\redis\hiredis\sdsAllocPtr(input_s)
  ```

  **Реализация C:** [sds.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-290)

  Источник: [sds.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-288) · [sds.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-270) · [Адаптер LMX: db.lm2:20034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20034)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ea7d1363dddcc81).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:270 (hiredis: sdsAllocPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-270) · [Адаптер LMX: db.lm2:20034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20034)

- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20052)

  Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

  **Форма вызова [`sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L20052):**

  ```lm2
  db\redis\hiredis\sdsAllocSize(input_s)
  ```

  <a id="worked-capi_c372b436a49df255"></a>
  **Пример на LMX · `sdsAllocSize`**

  Сравним результат `sdsAllocSize` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := db\redis\hiredis\sdsAllocSize(s)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sds.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-283)

  Источник: [sds.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-276) · [sds.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20045)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c372b436a49df255).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:269 (hiredis: sdsAllocSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20045)

- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L18829)

  Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

  **Форма вызова [`sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L18829):**

  ```lm2
  db\redis\hiredis\sdsIncrLen(input_s input_incr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется для фиксации длины string после того, как пользователь вызывает sdsMakeRoomFor(), записывает что-то после конца текущей string и, наконец, ему необходимо установить новую длину.

  Примечание. Для обрезки string вправо можно использовать отрицательное приращение.

  Пример использования:

  Используя sdsIncrLen() и sdsMakeRoomFor(), можно смонтировать следующую схему, чтобы переносить byte, поступающие из ядра, в конец string sds без копирования в промежуточный buffer:

  Олдлен = SDSLEN(ы); с = sdsMakeRoomFor(s, BUFFER_SIZE); nread = read(fd, s+oldlen, BUFFER_SIZE); ... проверьте nread <= 0 и обработайте его...
  sdsIncrLen(s, nread);

  </details>

  **Реализация C:** [sds.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-317)

  Источник: [sds.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-294) · [sds.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:18821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18821)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d65909a53c2109f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:267 (hiredis: sdsIncrLen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:18821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18821)

- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L18860)

  function низкого уровня, доступные пользователю API

  **Форма вызова [`sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L18860):**

  ```lm2
  db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Увеличьте свободное пространство в конце string sds, чтобы вызывающая сторона была уверена, что после вызова этой function можно будет перезаписать до дополнительных byte после конца string, плюс еще один byte для нулевого термина.

  Примечание: это не меняет *длину* string sds, возвращаемой function sdslen(), а изменяет только имеющееся у нас свободное буферное пространство.

  </details>

  **Реализация C:** [sds.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-197)

  Источник: [sds.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-191) · [sds.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_625857ea8da979dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:266 (hiredis: sdsMakeRoomFor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-266) · [Адаптер LMX: db.lm2:18852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852)

- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20030)

  Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

  **Форма вызова [`sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L20030):**

  ```lm2
  db\redis\hiredis\sdsRemoveFreeSpace(input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-250)

  Источник: [sds.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-244) · [sds.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20023)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0e8553d2517efa63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:268 (hiredis: sdsRemoveFreeSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20023)

- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L17674)

  **Форма вызова [`sdsTest`](../../docs/core_catalog/bindings/db.lm2#L17674):**

  ```lm2
  db\redis\hiredis\sdsTest(input_argc input_argv)
  ```

  Источник: [sds.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:17667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17667)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3140008981a5ca51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:281 (hiredis: sdsTest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:17667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17667)

- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L19612)

  **Форма вызова [`sds_free`](../../docs/core_catalog/bindings/db.lm2#L19612):**

  ```lm2
  db\redis\hiredis\sds_free(input_ptr)
  ```

  **Реализация C:** [sds.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1116)

  Источник: [sds.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:19603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cff81671f128a4bf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:278 (hiredis: sds_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:19603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20117)

  Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

  **Форма вызова [`sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20117):**

  ```lm2
  db\redis\hiredis\sds_malloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертки для allocator, используемых SDS. Обратите внимание, что SDS на самом деле будет просто использовать макросы, определенные в sdsalloc.h, чтобы избежать накладных расходов на вызовы function. Здесь мы определяем эти оболочки только для программ, с которыми связан SDS, если они хотят использовать внутренние компоненты SDS, даже если они используют другой allocator.

  </details>

  **Реализация C:** [sds.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1114)

  Источник: [sds.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1109) · [sds.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-272) · [Адаптер LMX: db.lm2:20104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1195bd3f70855df0).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:276 (hiredis: sds_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:20104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L17793)

  **Форма вызова [`sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L17793):**

  ```lm2
  db\redis\hiredis\sds_realloc(input_ptr input_size)
  ```

  **Реализация C:** [sds.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1115)

  Источник: [sds.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d5f2eea9b536de88).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:277 (hiredis: sds_realloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L16995)

  sdsalloc() = sdsavail() + sdslen()

  **Форма вызова [`sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L16995):**

  ```lm2
  db\redis\hiredis\sdsalloc(input_s)
  ```

  **Реализация в заголовке:** [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  Источник: [sds.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989) · [sds.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a07f1f7b78e3037c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:190 (hiredis: sdsalloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17000)

  **Форма вызова [`sdsavail`](../../docs/core_catalog/bindings/db.lm2#L17000):**

  ```lm2
  db\redis\hiredis\sdsavail(input_s)
  ```

  **Реализация в заголовке:** [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  Источник: [sds.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6f092252bab7e64b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:114 (hiredis: sdsavail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L18715)

  Добавьте указанную string C с нулевым термином к string sds 's'.

  **Форма вызова [`sdscat`](../../docs/core_catalog/bindings/db.lm2#L18715):**

  ```lm2
  db\redis\hiredis\sdscat(input_s input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-396)

  Источник: [sds.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-392) · [sds.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:18707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c663a12f3c6c3465).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:235 (hiredis: sdscat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:18707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)

- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_ea1817eabf280a90)

  **Форма вызова `sdscatfmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-584)

  Источник: [sds.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-248) · [Описание LMX: databases_hiredis.lmx:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ea1817eabf280a90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:248 (hiredis: sdscatfmt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-248) · [Описание LMX: databases_hiredis.lmx:518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-518)

- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L18816)

  Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

  **Форма вызова [`sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L18816):**

  ```lm2
  db\redis\hiredis\sdscatlen(input_s input_t input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-381)

  Источник: [sds.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-376) · [sds.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-234) · [Адаптер LMX: db.lm2:18805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18805)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_770021b9490020c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:234 (hiredis: sdscatlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-234) · [Адаптер LMX: db.lm2:18805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18805)

- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_22804c7b2d8d47ab)

  **Форма вызова `sdscatprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sds.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-559)

  Источник: [sds.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-242) · [Описание LMX: databases_hiredis.lmx:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_22804c7b2d8d47ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:242 (hiredis: sdscatprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-242) · [Описание LMX: databases_hiredis.lmx:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-520)

- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L18757)

  Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

  **Форма вызова [`sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L18757):**

  ```lm2
  db\redis\hiredis\sdscatrepr(input_s input_p input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-875)

  Источник: [sds.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-869) · [sds.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:18746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18746)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_15a8ebc275173bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:259 (hiredis: sdscatrepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:18746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18746)

- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L18800)

  Добавьте указанный SDS 't' к существующему SDS 's'.

  **Форма вызова [`sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L18800):**

  ```lm2
  db\redis\hiredis\sdscatsds(input_s input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  </details>

  **Реализация C:** [sds.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-404)

  Источник: [sds.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-400) · [sds.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-236) · [Адаптер LMX: db.lm2:18792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18792)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1219456f18aa2970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:236 (hiredis: sdscatsds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-236) · [Адаптер LMX: db.lm2:18792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18792)

- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L18787)

  Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

  **Форма вызова [`sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L18787):**

  ```lm2
  db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
  ```

  **Реализация C:** [sds.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-506)

  Источник: [sds.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-505) · [sds.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-240) · [Адаптер LMX: db.lm2:18777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18777)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_36effcd5d7e6769b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:240 (hiredis: sdscatvprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-240) · [Адаптер LMX: db.lm2:18777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18777)

- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20063)

  Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

  **Форма вызова [`sdsclear`](../../docs/core_catalog/bindings/db.lm2#L20063):**

  ```lm2
  db\redis\hiredis\sdsclear(input_s)
  ```

  **Реализация C:** [sds.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-186)

  Источник: [sds.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-182) · [sds.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_904e39db26b10c4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:252 (hiredis: sdsclear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L16975)

  Сравните две string SDS s1 и s2 с помощью memcmp().

  **Результат:** положителен, если s1 > s2.
  отрицательный, если s1 < s2.
  0, если s1 и s2 — одна и та же двоичная string.

  Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

  **Форма вызова [`sdscmp`](../../docs/core_catalog/bindings/db.lm2#L16975):**

  ```lm2
  db\redis\hiredis\sdscmp(input_s1 input_s2)
  ```

  **Реализация C:** [sds.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-784)

  Источник: [sds.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-773) · [sds.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16964)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eb5f7451e448fa2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:253 (hiredis: sdscmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16964)

- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L18723)

  Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

  **Форма вызова [`sdscpy`](../../docs/core_catalog/bindings/db.lm2#L18723):**

  ```lm2
  db\redis\hiredis\sdscpy(input_s input_t)
  ```

  **Реализация C:** [sds.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-423)

  Источник: [sds.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-421) · [sds.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:18707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b4ce178c3dd22948).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:238 (hiredis: sdscpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:18707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)

- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L18772)

  Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

  **Форма вызова [`sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L18772):**

  ```lm2
  db\redis\hiredis\sdscpylen(input_s input_t input_len)
  ```

  **Реализация C:** [sds.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-410)

  Источник: [sds.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-408) · [sds.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:18761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18761)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_208fff52ff97d2c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:237 (hiredis: sdscpylen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:18761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18761)

- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L16985)

  Дублируйте string SDS.

  **Форма вызова [`sdsdup`](../../docs/core_catalog/bindings/db.lm2#L16985):**

  ```lm2
  db\redis\hiredis\sdsdup(input_s)
  ```

  **Реализация C:** [sds.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-153)

  Источник: [sds.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-152) · [sds.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:16979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16979)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2573fd0ba47db05c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:231 (hiredis: sdsdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:16979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16979)

- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19145)

  Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

  **Форма вызова [`sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19145):**

  ```lm2
  db\redis\hiredis\sdsempty()
  ```

  **Реализация C:** [sds.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-142)

  Источник: [sds.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-140) · [sds.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:19139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19139)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_71b9a254666d4ec2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:230 (hiredis: sdsempty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:19139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19139)

- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20069)

  Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

  **Форма вызова [`sdsfree`](../../docs/core_catalog/bindings/db.lm2#L20069):**

  ```lm2
  db\redis\hiredis\sdsfree(input_s)
  ```

  **Реализация C:** [sds.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-158)

  Источник: [sds.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-157) · [sds.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_571e7a3d75625160).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:232 (hiredis: sdsfree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18615)

  Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

  **Форма вызова [`sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18615):**

  ```lm2
  db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
  ```

  **Реализация C:** [sds.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-862)

  Источник: [sds.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-861) · [sds.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18608)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6070977ddb5dcee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:255 (hiredis: sdsfreesplitres)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:18608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18608)

- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17238)

  Создайте string sds из длинного значения. Это намного быстрее, чем:

  **Форма вызова [`sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L17238):**

  ```lm2
  db\redis\hiredis\sdsfromlonglong(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sdscatprintf(sdsempty(),"%lld\n", значение);

  </details>

  **Реализация C:** [sds.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-498)

  Источник: [sds.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-494) · [sds.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-258) · [Адаптер LMX: db.lm2:17232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17232)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7bc95fdc5e030697).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:258 (hiredis: sdsfromlonglong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-258) · [Адаптер LMX: db.lm2:17232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17232)

- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L18883)

  Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

  **Форма вызова [`sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L18883):**

  ```lm2
  db\redis\hiredis\sdsgrowzero(input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если указанная длина меньше текущей длины, никакая операция не выполняется.

  </details>

  **Реализация C:** [sds.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-363)

  Источник: [sds.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-358) · [sds.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18874)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e28f98ce51d45b5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:233 (hiredis: sdsgrowzero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18874)

- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L18870)

  **Форма вызова [`sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L18870):**

  ```lm2
  db\redis\hiredis\sdsinclen(input_s input_inc)
  ```

  **Реализация в заголовке:** [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)

  Источник: [sds.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ac4646f1a3f022cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:164 (hiredis: sdsinclen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)

- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18573)

  Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

  **Форма вызова [`sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L18573):**

  ```lm2
  db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
  ```

  **Реализация C:** [sds.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1086)

  Источник: [sds.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1084) · [sds.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:18563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_62cc635fee6ac47e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:262 (hiredis: sdsjoin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:18563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18563)

- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L18651)

  Аналогично sdsjoin, но объединяет array string SDS.

  **Форма вызова [`sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L18651):**

  ```lm2
  db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
  ```

  **Реализация C:** [sds.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1098)

  Источник: [sds.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1097) · [sds.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:18639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18639)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1aeb3ac667375cb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:263 (hiredis: sdsjoinsds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:18639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18639)

- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L17005)

  **Форма вызова [`sdslen`](../../docs/core_catalog/bindings/db.lm2#L17005):**

  ```lm2
  db\redis\hiredis\sdslen(input_s)
  ```

  **Реализация в заголовке:** [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  Источник: [sds.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7c33f7f035161c35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:97 (hiredis: sdslen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L18741)

  Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

  **Форма вызова [`sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L18741):**

  ```lm2
  db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например: sdsmapchars(mystring, "ho", "01", 2)
   приведет к преобразованию string "hello" в "0ell1".

  function возвращает pointer string sds, который всегда совпадает с pointer ввода, поскольку изменение размера не требуется.

  </details>

  **Реализация C:** [sds.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1070)

  Источник: [sds.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1061) · [sds.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:18728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18728)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cb6a6d6763f47f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:261 (hiredis: sdsmapchars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:18728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18728)

- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L16927)

  Создайте новую string sds, начиная с string C с нулевым завершением.

  **Форма вызова [`sdsnew`](../../docs/core_catalog/bindings/db.lm2#L16927):**

  ```lm2
  db\redis\hiredis\sdsnew(input_init)
  ```

  **Реализация C:** [sds.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-147)

  Источник: [sds.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-146) · [sds.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-229) · [Адаптер LMX: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de12b44eb4bf15d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:229 (hiredis: sdsnew)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-229) · [Адаптер LMX: db.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)

- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L17649)

  Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

  **Форма вызова [`sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L17649):**

  ```lm2
  db\redis\hiredis\sdsnewlen(input_init input_initlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string всегда заканчивается нулем (все string sds всегда заканчиваются), поэтому даже если вы создаете string sds с помощью:

  mystring = sdsnewlen("abc",3);

  Вы можете напечатать string с помощью printf(), так как в конце string есть неявный \0. Однако string является двоичной и может содержать символы \0 в середине, поскольку длина хранится в заголовке sds.

  </details>

  **Реализация C:** [sds.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-83)

  Источник: [sds.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-71) · [sds.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-228) · [Адаптер LMX: db.lm2:17640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17640)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_de7fa1cce642e54b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:228 (hiredis: sdsnewlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-228) · [Адаптер LMX: db.lm2:17640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17640)

- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L18847)

  Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

  **Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
  0 об успехе.

  Пример:

  s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

  **Форма вызова [`sdsrange`](../../docs/core_catalog/bindings/db.lm2#L18847):**

  ```lm2
  db\redis\hiredis\sdsrange(input_s input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  начало и конец могут быть отрицательными, где -1 означает последний символ string, -2 — предпоследний символ и т. д.

  Интервал является инклюзивным, поэтому начальный и конечный символы будут частью результирующей string.

  string изменяется на месте.

  </details>

  **Реализация C:** [sds.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-729)

  Источник: [sds.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-709) · [sds.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18834)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_89268329fd5df91a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:250 (hiredis: sdsrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18834)

- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L18893)

  **Форма вызова [`sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L18893):**

  ```lm2
  db\redis\hiredis\sdssetalloc(input_s input_newlen)
  ```

  **Реализация в заголовке:** [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

  Источник: [sds.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b8a0ebd788edd852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:207 (hiredis: sdssetalloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L18899)

  **Форма вызова [`sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L18899):**

  ```lm2
  db\redis\hiredis\sdssetlen(input_s input_newlen)
  ```

  **Реализация в заголовке:** [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

  Источник: [sds.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1ef63e9b3ad0032a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:140 (hiredis: sdssetlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17622)

  Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

  **Форма вызова [`sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L17622):**

  ```lm2
  db\redis\hiredis\sdssplitargs(input_line input_argc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  foo bar "newline are supported\n" и "\xff\x00otherstuff"

  Количество argument сохраняется в *argc, и возвращается array sds.

  Вызывающая сторона должна освободить результирующий array string sds с помощью sdsfreesplitres().

  Обратите внимание, что sdscatrepr() может конвертировать string обратно в string в кавычках в том же format, который может анализировать sdssplitargs().

  function возвращает выделенные token в случае успеха, даже если входная string пуста, или NULL, если входные данные содержат несбалансированные кавычки или закрытые кавычки, за которыми следуют символы без пробелов, например: "foo"bar или «foo».

  </details>

  **Реализация C:** [sds.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-943)

  Источник: [sds.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-924) · [sds.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-260) · [Адаптер LMX: db.lm2:17614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ecdf24d0dd115d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:260 (hiredis: sdssplitargs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-260) · [Адаптер LMX: db.lm2:17614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17614)

- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17594)

  Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

  **Форма вызова [`sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L17594):**

  ```lm2
  db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При нехватке memory возвращается string нулевой длины и разделитель нулевой длины NULL.

  Обратите внимание, что 'sep' может разбивать string с помощью многосимвольного разделителя. Например, sdssplit("foo_-_bar","_-_");  вернет два элемента "foo" и "bar".

  Эта версия function является бинарно-безопасной, но требует argument длины. sdssplit() — это та же function, но для string с нулевым завершением.

  </details>

  **Реализация C:** [sds.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-812)

  Источник: [sds.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-796) · [sds.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b17891cf6ecd908).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:254 (hiredis: sdssplitlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17579)

- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20075)

  Примените tolower() к каждому символу string SDS 's'.

  **Форма вызова [`sdstolower`](../../docs/core_catalog/bindings/db.lm2#L20075):**

  ```lm2
  db\redis\hiredis\sdstolower(input_s)
  ```

  **Реализация C:** [sds.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-760)

  Источник: [sds.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-759) · [sds.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_dcd2fb8040cfc31d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:256 (hiredis: sdstolower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20081)

  Примените toupper() к каждому символу string SDS 's'.

  **Форма вызова [`sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L20081):**

  ```lm2
  db\redis\hiredis\sdstoupper(input_s)
  ```

  **Реализация C:** [sds.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-767)

  Источник: [sds.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-766) · [sds.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c891d56da70276e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:257 (hiredis: sdstoupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L18703)

  Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

  **Форма вызова [`sdstrim`](../../docs/core_catalog/bindings/db.lm2#L18703):**

  ```lm2
  db\redis\hiredis\sdstrim(input_s input_cset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова измененная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

  Пример:

  s = sdsnew("AA...AA.a.aa.aHelloWorld     :::"); s = sdstrim(s,"Aa. :"); printf("%s\n", с);

  Вывод будет просто "Hello World".

  </details>

  **Реализация C:** [sds.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-694)

  Источник: [sds.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-680) · [sds.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:18694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0b44087a60a6b5ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:249 (hiredis: sdstrim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:18694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18694)

- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20088)

  Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

  **Форма вызова [`sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L20088):**

  ```lm2
  db\redis\hiredis\sdsupdatelen(input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function полезна, когда string sds каким-либо образом взломана вручную, как в следующем примере:

  s = sdsnew("foobar"); s[2] = '\0';
  sdsupdatelen(s); printf("%d\n", sdslen(s));

  Выходные данные будут "2", но если мы закомментируем вызов sdsupdatelen(), выходные данные будут "6", поскольку string была изменена, но логическая длина останется 6 byte.

  </details>

  **Реализация C:** [sds.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-177)

  Источник: [sds.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-163) · [sds.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_945373c122e9a167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:251 (hiredis: sdsupdatelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:20056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L19690)

  **Форма вызова [`freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L19690):**

  ```lm2
  db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
  ```

  **Реализация в заголовке:** [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19685)

  Источник: [macosx.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19685)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_488d49dfcff1691e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20100)

  **Форма вызова [`hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20100):**

  ```lm2
  db\redis\hiredis\hi_calloc(input_nmemb input_size)
  ```

  **Реализация C:** [alloc.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-70)

  **Реализация в заголовке:** [alloc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:20093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20093)

  Источник: [alloc.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:20093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20093)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bdfd54abc10f2e40).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L19607)

  **Форма вызова [`hi_free`](../../docs/core_catalog/bindings/db.lm2#L19607):**

  ```lm2
  db\redis\hiredis\hi_free(input_ptr)
  ```

  **Реализация C:** [alloc.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-86)

  **Реализация в заголовке:** [alloc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

  Источник: [alloc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:19603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7b9f5be111eda8f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20109)

  **Форма вызова [`hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20109):**

  ```lm2
  db\redis\hiredis\hi_malloc(input_size)
  ```

  **Реализация C:** [alloc.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-66)

  **Реализация в заголовке:** [alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:20104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

  Источник: [alloc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:20104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_db3d2228f8aae427).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L17787)

  **Форма вызова [`hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L17787):**

  ```lm2
  db\redis\hiredis\hi_realloc(input_ptr input_size)
  ```

  **Реализация C:** [alloc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-78)

  **Реализация в заголовке:** [alloc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

  Источник: [alloc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5ee611f80c09ef31).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L16959)

  **Форма вызова [`hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L16959):**

  ```lm2
  db\redis\hiredis\hi_strdup(input_str)
  ```

  **Реализация C:** [alloc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-82)

  **Реализация в заголовке:** [alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:16954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16954)

  Источник: [alloc.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:16954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16954)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_561f2934b320712c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19153)

  Сбросить allocator для использования значений по умолчанию в libc

  **Форма вызова [`hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19153):**

  ```lm2
  db\redis\hiredis\hiredisResetAllocators()
  ```

  **Реализация C:** [alloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-54)

  Источник: [alloc.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-53) · [alloc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:19148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5f2e7f93f9abcdca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19761)

  Переопределить allocator Hiredis теми, которые предоставлены пользователем.

  **Форма вызова [`hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L19761):**

  ```lm2
  db\redis\hiredis\hiredisSetAllocators(input_ha)
  ```

  <a id="worked-capi_1deb0c51eaec7ca4"></a>
  **Пример на LMX · `hiredisSetAllocators`**

  Соберём входные данные для `hiredisSetAllocators` в одном описании метода.

  ```lm2
  ReadHiredisSetAllocators:
      @db\redis\hiredis\hiredisAllocFuncs: ha
      return: db\redis\hiredis\hiredisAllocFuncs
      run:
          return: db\redis\hiredis\hiredisSetAllocators(ha)
  ```

  При вызове `run` получим значение типа `hiredisAllocFuncs`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [alloc.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-45)

  Источник: [alloc.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-44) · [alloc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:19755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19755)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1deb0c51eaec7ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L19900)

  **Фрагмент исходного примера:**

  ```c
      c = redisConnectWithTimeout(hostname, port, timeout);
  }
  if (c == NULL || c->err) {
      if (c) {
          printf("Connection error: %s\n", c->errstr);
          redisFree(c);
      } else {
          printf("Connection error: can't allocate redis context\n");
      }
      exit(1);
  }

  /* PING server */
  ```

  Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`redisFree`](../../docs/core_catalog/bindings/db.lm2#L19900):**

  ```lm2
  db\redis\hiredis\redisFree(input_c)
  ```

  **Реализация C:** [hiredis.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-737)

  Источник: [hiredis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:19896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896) · [example.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_14aab942ef923835).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:328 (hiredis: redisFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:19896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896)

- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L19892)

  **Форма вызова [`redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L19892):**

  ```lm2
  db\redis\hiredis\redisFreeKeepFd(input_c)
  ```

  **Реализация C:** [hiredis.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-764)

  Источник: [hiredis.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-329) · [Адаптер LMX: db.lm2:19887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19887)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a5f503659de112ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:329 (hiredis: redisFreeKeepFd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-329) · [Адаптер LMX: db.lm2:19887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19887)

- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L19965)

  **Форма вызова [`win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L19965):**

  ```lm2
  db\redis\hiredis\win32_freeaddrinfo(input_res)
  ```

  **Реализация C:** [sockcompat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-149)

  Источник: [sockcompat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:19961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19961)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5720252c7608f449).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18402)

  Запишите output buffer в socket.

  **Форма вызова [`redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L18402):**

  ```lm2
  db\redis\hiredis\redisBufferWrite(input_c input_done)
  ```

  <a id="worked-capi_a52bcefafbc2c14e"></a>
  **Пример на LMX · `redisBufferWrite`**

  Сверим ответ `redisBufferWrite` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\redis\hiredis\redisBufferWrite(c done)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает REDIS_OK, когда buffer пуст или (часть) buffer была успешно записана в socket. Когда buffer пуст после операции записи, "done" устанавливается в 1 (если задан).

  Возвращает REDIS_ERR, если в базовой function c->funcs->write произошла неисправимая ошибка.

  </details>

  **Реализация C:** [hiredis.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1011)

  Источник: [hiredis.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1002) · [hiredis.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-331) · [Адаптер LMX: db.lm2:18394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a52bcefafbc2c14e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:331 (hiredis: redisBufferWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-331) · [Адаптер LMX: db.lm2:18394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18394)

<a id="purpose-resources"></a>
## Служебные операции

Служебные интерфейсы выбирают сервер, управляют таймерами, читают статистику и связывают клиент с внешним циклом событий. APR Redis и hiredis сохраняют собственные контексты и правила освобождения.

### Серверы, ключи и счётчики

| Аргументы | Назначение и использование |
| --- | --- |
| `rc`, `rs` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `host`, `port` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `flags`, `timeout` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `key`, `data`, `data_len`, `data_size`, `inc`, `new_value`, `values`, `stats` | Ключ, данные и их длина; inc изменяет численный счётчик, new_value получает обновлённое значение. values/stats принимают набор ответов или статистику. |
| `baton`, `p`, `data_pool`, `temp_pool`, `min`, `smax`, `max`, `ttl` | Пулы памяти и пользовательское состояние; min/smax/max и ttl ограничивают пул соединений, rwto задаёт таймаут чтения/записи. |

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L16724)

  Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

  **Форма вызова [`apr_redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L16724):**

  ```lm2
  db\redis\apr_util\redis_add_server(input_rc input_server)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

  </details>

  **Реализация C:** [apr_redis.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-143)

  Источник: [apr_redis.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-176) · [Адаптер LMX: db.lm2:16716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16716) · [apr_redis.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-184) · [Адаптер LMX: db.lm2:16716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02111ffbc879e844).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L16461)

  Создает новый клиентский object redisd.

  **Форма вызова [`apr_redis_create`](../../docs/core_catalog/bindings/db.lm2#L16461):**

  ```lm2
  db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
  ```

  **Реализация C:** [apr_redis.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-483)

  Источник: [apr_redis.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:16449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16449) · [apr_redis.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-246) · [Адаптер LMX: db.lm2:16449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0e1566f5fa06fc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16557)

  Уменьшает значение

  **Форма вызова [`apr_redis_decr`](../../docs/core_catalog/bindings/db.lm2#L16557):**

  ```lm2
  db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
  ```

  **Реализация C:** [apr_redis.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1403)

  Источник: [apr_redis.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:16545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545) · [apr_redis.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:16545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa565f194e81e59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16597)

  Удаляет ключ с сервера

  **Форма вызова [`apr_redis_delete`](../../docs/core_catalog/bindings/db.lm2#L16597):**

  ```lm2
  db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
  ```

  **Реализация C:** [apr_redis.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1030)

  Источник: [apr_redis.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-298) · [Адаптер LMX: db.lm2:16587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16587) · [apr_redis.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-304) · [Адаптер LMX: db.lm2:16587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_58d75b1a88e7f02f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L16705)

  Отключить сервер

  **Форма вызова [`apr_redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L16705):**

  ```lm2
  db\redis\apr_util\redis_disable_server(input_rc input_rs)
  ```

  **Реализация C:** [apr_redis.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-297)

  Источник: [apr_redis.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-208) · [Адаптер LMX: db.lm2:16697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697) · [apr_redis.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-213) · [Адаптер LMX: db.lm2:16697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a3d190135de4c7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L16712)

  Позволяет снова использовать сервер

  **Форма вызова [`apr_redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L16712):**

  ```lm2
  db\redis\apr_util\redis_enable_server(input_rc input_rs)
  ```

  **Реализация C:** [apr_redis.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-285)

  Источник: [apr_redis.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-199) · [Адаптер LMX: db.lm2:16697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697) · [apr_redis.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:16697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_adb2913a005881ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16582)

  Находит object сервера на основе пары имя хоста/порт.

  **Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

  **Форма вызова [`apr_redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L16582):**

  ```lm2
  db\redis\apr_util\redis_find_server(input_rc input_host input_port)
  ```

  **Реализация C:** [apr_redis.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-219)

  Источник: [apr_redis.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-188) · [Адаптер LMX: db.lm2:16571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571) · [apr_redis.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:16571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6c9ccb4c518c0e89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16540)

  Выбирает сервер на основе хеша

  **Результат:** сервер, который контролирует указанный хэш

  **Форма вызова [`apr_redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L16540):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
  ```

  <a id="worked-capi_0ea96f1bf90f2e84"></a>
  **Пример на LMX · `apr_redis_find_server_hash`**

  Сохраним адрес, возвращённый `redis_find_server_hash`, и проверим его перед обращением к данным.

  ```lm2
  @db\redis\apr_util\apr_redis_server_t: address := db\redis\apr_util\redis_find_server_hash(rc hash)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_redis_hash

  </details>

  **Реализация C:** [apr_redis.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-158)

  Источник: [apr_redis.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:16531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531) · [apr_redis.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:16531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ea96f1bf90f2e84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16444)

  выбор сервера, совместимого со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16444):**

  ```lm2
  db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
  ```

  **Реализация C:** [apr_redis.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-169)

  Источник: [apr_redis.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-169) · [Адаптер LMX: db.lm2:16433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16433) · [apr_redis.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:16433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a13472fb8435ba91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L16675)

  Получает значение с сервера, распределяя значение из p

  **Форма вызова [`apr_redis_getp`](../../docs/core_catalog/bindings/db.lm2#L16675):**

  ```lm2
  db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
  ```

  **Реализация C:** [apr_redis.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-938)

  Источник: [apr_redis.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:16659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16659) · [apr_redis.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:16659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f21095fc223f0872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16614)

  Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

  **Результат:** crc32 хеш данных

  **Форма вызова [`apr_redis_hash`](../../docs/core_catalog/bindings/db.lm2#L16614):**

  ```lm2
  db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-603)

  Источник: [apr_redis.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:16602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16602) · [apr_redis.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:16602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b24fb25c54aac5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16419)

  Чистый хеш CRC32. Используется некоторыми клиентами.

  **Форма вызова [`apr_redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L16419):**

  ```lm2
  db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-579)

  Источник: [apr_redis.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408) · [apr_redis.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4505ddcc0ec4daa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16428)

  хэш, совместимый со стандартным клиентом Perl.

  **Форма вызова [`apr_redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L16428):**

  ```lm2
  db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_redis.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-593)

  Источник: [apr_redis.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-152) · [Адаптер LMX: db.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408) · [apr_redis.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-155) · [Адаптер LMX: db.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_960531d96badc468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16566)

  Увеличивает значение

  **Форма вызова [`apr_redis_incr`](../../docs/core_catalog/bindings/db.lm2#L16566):**

  ```lm2
  db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
  ```

  **Реализация C:** [apr_redis.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1397)

  Источник: [apr_redis.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:16545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545) · [apr_redis.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-335) · [Адаптер LMX: db.lm2:16545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ef8ec22de442f1ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L16518)

  Запросить INFO сервера

  **Форма вызова [`apr_redis_info`](../../docs/core_catalog/bindings/db.lm2#L16518):**

  ```lm2
  db\redis\apr_util\redis_info(input_rs input_p input_baton)
  ```

  **Реализация C:** [apr_redis.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1159)

  Источник: [apr_redis.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-318) · [Адаптер LMX: db.lm2:16508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508) · [apr_redis.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:16508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_38172d803dec10d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L16692)

  Получает несколько значений с сервера, распределяя значения из p

  **Форма вызова [`apr_redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L16692):**

  ```lm2
  db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
  ```

  **Реализация C:** [apr_redis.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1409)

  Источник: [apr_redis.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-358) · [Адаптер LMX: db.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16680) · [apr_redis.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-368) · [Адаптер LMX: db.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6263fa623c9a745).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L16735)

  Пингует сервер

  **Форма вызова [`apr_redis_ping`](../../docs/core_catalog/bindings/db.lm2#L16735):**

  ```lm2
  db\redis\apr_util\redis_ping(input_rs)
  ```

  **Реализация C:** [apr_redis.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1112)

  Источник: [apr_redis.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:16729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16729) · [apr_redis.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-356) · [Адаптер LMX: db.lm2:16729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_11ab2d4c063bdbd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16488)

  Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

  **Форма вызова [`apr_redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L16488):**

  ```lm2
  db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_reslist_create

  </details>

  **Реализация C:** [apr_redis.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-425)

  Источник: [apr_redis.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-216) · [Адаптер LMX: db.lm2:16466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16466) · [apr_redis.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:16466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_412f78c8ad3acb3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L16633)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_set`](../../docs/core_catalog/bindings/db.lm2#L16633):**

  ```lm2
  db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
  ```

  **Реализация C:** [apr_redis.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-639)

  Источник: [apr_redis.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:16619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16619) · [apr_redis.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:16619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_80c8ecce28d0e018).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16654)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_redis_setex`](../../docs/core_catalog/bindings/db.lm2#L16654):**

  ```lm2
  db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **Реализация C:** [apr_redis.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-740)

  Источник: [apr_redis.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-282) · [Адаптер LMX: db.lm2:16638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16638) · [apr_redis.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-291) · [Адаптер LMX: db.lm2:16638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0a2ec092cfb05510).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16503)

  Запросить сервер для получения статистики

  **Форма вызова [`apr_redis_stats`](../../docs/core_catalog/bindings/db.lm2#L16503):**

  ```lm2
  db\redis\apr_util\redis_stats(input_rs input_p input_stats)
  ```

  **Реализация C:** [apr_redis.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1520)

  Источник: [apr_redis.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-443) · [Адаптер LMX: db.lm2:16493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16493) · [apr_redis.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-449) · [Адаптер LMX: db.lm2:16493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_583fa44a8e49f382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L16526)

  Запросить версию сервера

  **Форма вызова [`apr_redis_version`](../../docs/core_catalog/bindings/db.lm2#L16526):**

  ```lm2
  db\redis\apr_util\redis_version(input_rs input_p input_baton)
  ```

  **Реализация C:** [apr_redis.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1221)

  Источник: [apr_redis.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:16508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508) · [apr_redis.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-314) · [Адаптер LMX: db.lm2:16508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dba297c8f4325cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17429)

  При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

  **Форма вызова [`ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L17429):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
  ```

  Источник: [ffc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:17418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17418) · [ffc.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17418)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c20f64d947d812e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17445)

  **Форма вызова [`ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L17445):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
  ```

  **Реализация в заголовке:** [ffc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3252) · [Адаптер LMX: db.lm2:17434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17434)

  Источник: [ffc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:17434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17434)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9f6bb8556ee14c00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17473)

  **Форма вызова [`ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L17473):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
  ```

  <a id="worked-capi_84adb41ef766db8e"></a>
  **Пример на LMX · `ffc_from_chars_float`**

  Соберём входные данные для `ffc_from_chars_float` в одном описании метода.

  ```lm2
  ReadFfcFromCharsFloat:
      const: @char: start
      const: @char: end
      @float: givenOut
      return: db\redis\hiredis\ffc_result
      run:
          return: db\redis\hiredis\ffc_from_chars_float(start end givenOut)
  ```

  При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

  Источник: [ffc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:17464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17464)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84adb41ef766db8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17489)

  **Форма вызова [`ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L17489):**

  ```lm2
  db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
  ```

  **Реализация в заголовке:** [ffc.h:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3278) · [Адаптер LMX: db.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17478)

  Источник: [ffc.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-264) · [Адаптер LMX: db.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17478)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_f85d584416170f96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19399)

  **Форма вызова [`redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19399):**

  ```lm2
  db\redis\hiredis\redisAeAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ae.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a729ce022c8e7f65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L17890)

  **Форма вызова [`redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L17890):**

  ```lm2
  db\redis\hiredis\redisAeAttach(input_loop input_ac)
  ```

  **Реализация в заголовке:** [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:17883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17883)

  Источник: [ae.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:17883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17883)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_52bd84af92e0f68e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19404)

  **Форма вызова [`redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L19404):**

  ```lm2
  db\redis\hiredis\redisAeCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ae.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_061c000d7963d72d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19414)

  **Форма вызова [`redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19414):**

  ```lm2
  db\redis\hiredis\redisAeDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ae.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_bae0f1fffd9ea52f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19424)

  **Форма вызова [`redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19424):**

  ```lm2
  db\redis\hiredis\redisIvykisAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ivykis.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5344a5e34dddbe7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L19780)

  **Форма вызова [`redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L19780):**

  ```lm2
  db\redis\hiredis\redisIvykisAttach(input_ac)
  ```

  **Реализация в заголовке:** [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

  Источник: [ivykis.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_803804b828958406).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19429)

  **Форма вызова [`redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L19429):**

  ```lm2
  db\redis\hiredis\redisIvykisCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ivykis.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ad04ea2705820db9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19439)

  **Форма вызова [`redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19439):**

  ```lm2
  db\redis\hiredis\redisIvykisDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [ivykis.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a420727fbda1435).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19449)

  **Форма вызова [`redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19449):**

  ```lm2
  db\redis\hiredis\redisLibevAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0f5f29223203528c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L19660)

  **Форма вызова [`redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L19660):**

  ```lm2
  db\redis\hiredis\redisLibevAttach(input_ac)
  ```

  <a id="worked-capi_d697c81ed25abb1d"></a>
  **Пример на LMX · `redisLibevAttach`**

  Сверим ответ `redisLibevAttach` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\redis\hiredis\redisLibevAttach(ac)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:19654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19654)

  Источник: [libev.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:19654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19654)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d697c81ed25abb1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19454)

  **Форма вызова [`redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L19454):**

  ```lm2
  db\redis\hiredis\redisLibevCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9d87d56092f09fcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19464)

  **Форма вызова [`redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19464):**

  ```lm2
  db\redis\hiredis\redisLibevDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fa768db5a9553699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19469)

  **Форма вызова [`redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19469):**

  ```lm2
  db\redis\hiredis\redisLibevStopTimer(input_privdata)
  ```

  **Реализация в заголовке:** [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libev.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d7e12583337ca943).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19504)

  **Форма вызова [`redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19504):**

  ```lm2
  db\redis\hiredis\redisLibhvAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libhv.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6964d195f2d3ff73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18043)

  **Форма вызова [`redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L18043):**

  ```lm2
  db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
  ```

  **Реализация в заголовке:** [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:18036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18036)

  Источник: [libhv.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:18036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18036)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512c7fb10db7b3e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19509)

  **Форма вызова [`redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19509):**

  ```lm2
  db\redis\hiredis\redisLibhvCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libhv.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_182d170259738625).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19519)

  **Форма вызова [`redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19519):**

  ```lm2
  db\redis\hiredis\redisLibhvDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libhv.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a83fa4edba7662e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19529)

  **Форма вызова [`redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19529):**

  ```lm2
  db\redis\hiredis\redisLibuvAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libuv.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9ee686d3535eca00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18185)

  **Форма вызова [`redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L18185):**

  ```lm2
  db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
  ```

  **Реализация в заголовке:** [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18178)

  Источник: [libuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18178)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_0903a6bfd11a53df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19534)

  **Форма вызова [`redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L19534):**

  ```lm2
  db\redis\hiredis\redisLibuvCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libuv.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_876b7bc4111d9397).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19544)

  **Форма вызова [`redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19544):**

  ```lm2
  db\redis\hiredis\redisLibuvDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [libuv.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fc56578a3e0ac071).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/help/databases_hiredis.md#method-capi_cafc2c3b84540eff)

  **Форма вызова `c99_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

  Источник: [win32.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cafc2c3b84540eff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L17906)

  **Форма вызова [`c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L17906):**

  ```lm2
  db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
  ```

  **Реализация в заголовке:** [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17895)

  Источник: [win32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17895)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45d67b73f59a1b65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L17970)

  Добавить элемент в целевую hash table

  **Форма вызова [`dictAdd`](../../docs/core_catalog/bindings/db.lm2#L17970):**

  ```lm2
  db\redis\hiredis\dictAdd(input_ht input_key input_val)
  ```

  **Реализация C:** [dict.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-141)

  Источник: [dict.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-140) · [dict.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:17960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17960)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6c985de3d60a1217).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L17931)

  Создайте новую hash table

  **Форма вызова [`dictCreate`](../../docs/core_catalog/bindings/db.lm2#L17931):**

  ```lm2
  db\redis\hiredis\dictCreate(input_type input_privDataPtr)
  ```

  **Реализация C:** [dict.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-74)

  Источник: [dict.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-73) · [dict.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:17922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17922)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b88b58751d0c0b8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L17944)

  Найти и удалить элемент

  **Форма вызова [`dictDelete`](../../docs/core_catalog/bindings/db.lm2#L17944):**

  ```lm2
  db\redis\hiredis\dictDelete(input_ht input_key)
  ```

  **Реализация C:** [dict.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-194)

  Источник: [dict.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-193) · [dict.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:17936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17936)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_84f36d21d82a24e4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L17992)

  Разверните или создайте хеш-таблицу

  **Форма вызова [`dictExpand`](../../docs/core_catalog/bindings/db.lm2#L17992):**

  ```lm2
  db\redis\hiredis\dictExpand(input_ht input_size)
  ```

  **Реализация C:** [dict.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-92)

  Источник: [dict.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-91) · [dict.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:17984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eab6179b517c14eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L17955)

  **Форма вызова [`dictFind`](../../docs/core_catalog/bindings/db.lm2#L17955):**

  ```lm2
  db\redis\hiredis\dictFind(input_ht input_key)
  ```

  **Реализация C:** [dict.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-255)

  Источник: [dict.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17948)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_44143ce98ef4e967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L17635)

  API

  **Форма вызова [`dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L17635):**

  ```lm2
  db\redis\hiredis\dictGenHashFunction(input_buf input_len)
  ```

  <a id="worked-capi_b61fc4bffd70b419"></a>
  **Пример на LMX · `dictGenHashFunction`**

  Сверим ответ `dictGenHashFunction` с контрольным значением `expected` того же типа.

  ```lm2
  uint: observed := db\redis\hiredis\dictGenHashFunction(buf len)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Общая хэш-function (популярная от Бернштейна).
  Я протестировал несколько, и это было лучшее.

  </details>

  **Реализация C:** [dict.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-54)

  Источник: [dict.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-52) · [dict.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:17627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17627)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b61fc4bffd70b419).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L17917)

  **Форма вызова [`dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L17917):**

  ```lm2
  db\redis\hiredis\dictInitIterator(input_iter input_ht)
  ```

  **Реализация C:** [dict.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-270)

  Источник: [dict.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17911)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_8674c7657b82480d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L19741)

  **Форма вызова [`dictNext`](../../docs/core_catalog/bindings/db.lm2#L19741):**

  ```lm2
  db\redis\hiredis\dictNext(input_iter)
  ```

  **Реализация C:** [dict.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-277)

  Источник: [dict.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19736)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1222f651ba47fe69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L19731)

  Очистить и освободить hash table

  **Форма вызова [`dictRelease`](../../docs/core_catalog/bindings/db.lm2#L19731):**

  ```lm2
  db\redis\hiredis\dictRelease(input_ht)
  ```

  **Реализация C:** [dict.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-250)

  Источник: [dict.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-249) · [dict.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:19726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19726)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_eec8535436eb8863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L17979)

  Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

  **Форма вызова [`dictReplace`](../../docs/core_catalog/bindings/db.lm2#L17979):**

  ```lm2
  db\redis\hiredis\dictReplace(input_ht input_key input_val)
  ```

  **Реализация C:** [dict.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-169)

  Источник: [dict.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-165) · [dict.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:17960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17960)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0afef6809a7fa0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L19990)

  **Форма вызова [`on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L19990):**

  ```lm2
  db\redis\hiredis\on_timer_close(input_handle)
  ```

  **Реализация в заголовке:** [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

  Источник: [libuv.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0726c60d4af8a88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L19857)

  **Форма вызова [`redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L19857):**

  ```lm2
  db\redis\hiredis\redisCheckSocketError(input_c)
  ```

  **Реализация C:** [net.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-433)

  Источник: [net.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_559ad4b4f88b4b10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L19863)

  Включите соединение KeepAlive.

  **Форма вызова [`redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L19863):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAlive(input_c)
  ```

  **Реализация C:** [hiredis.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-962)

  Источник: [hiredis.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-961) · [hiredis.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-325) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_955be16b68d646f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:325 (hiredis: redisEnableKeepAlive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-325) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18327)

  **Форма вызова [`redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18327):**

  ```lm2
  db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
  ```

  **Реализация C:** [hiredis.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-957)

  Источник: [hiredis.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:18320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_7f76854790dd2ded).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:326 (hiredis: redisEnableKeepAliveWithInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:18320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18333)

  **Форма вызова [`redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18333):**

  ```lm2
  db\redis\hiredis\redisKeepAlive(input_c input_interval)
  ```

  **Реализация C:** [net.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-201)

  Источник: [net.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:18320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_1a890f2e8ae171a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19554)

  **Форма вызова [`redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19554):**

  ```lm2
  db\redis\hiredis\redisMacOSAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [macosx.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2695bb2b37d2fcd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18004)

  **Форма вызова [`redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L18004):**

  ```lm2
  db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
  ```

  **Реализация в заголовке:** [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17997)

  Источник: [macosx.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17997)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_16f3d21c09ed15a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19559)

  **Форма вызова [`redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L19559):**

  ```lm2
  db\redis\hiredis\redisMacOSCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [macosx.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_2a6f21834bd8d1de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19569)

  **Форма вызова [`redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19569):**

  ```lm2
  db\redis\hiredis\redisMacOSDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [macosx.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_cf81fd622f32f667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19579)

  **Форма вызова [`redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L19579):**

  ```lm2
  db\redis\hiredis\redisModuleAddWrite(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_9eb677e93dfe3e5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18031)

  **Форма вызова [`redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L18031):**

  ```lm2
  db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:18023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18023)

  Источник: [redismoduleapi.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:18023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18023)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e0f05508d838d2e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19584)

  **Форма вызова [`redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L19584):**

  ```lm2
  db\redis\hiredis\redisModuleCleanup(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_57cf7dc4da8adab9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19128)

  Проверьте, совместима ли версия Redis с адаптером.

  **Форма вызова [`redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L19128):**

  ```lm2
  db\redis\hiredis\redisModuleCompatibilityCheck()
  ```

  **Реализация в заголовке:** [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [Адаптер LMX: db.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

  Источник: [redismoduleapi.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116) · [redismoduleapi.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [Адаптер LMX: db.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_512bbb171abeae85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19594)

  **Форма вызова [`redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L19594):**

  ```lm2
  db\redis\hiredis\redisModuleDelWrite(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_e1f7947ecaa73fd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19599)

  **Форма вызова [`redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L19599):**

  ```lm2
  db\redis\hiredis\redisModuleStopTimer(input_privdata)
  ```

  **Реализация в заголовке:** [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  Источник: [redismoduleapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_b45cf12e162eb917).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L19905)

  **Форма вызова [`redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L19905):**

  ```lm2
  db\redis\hiredis\redisNetClose(input_c)
  ```

  **Реализация C:** [net.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-76)

  Источник: [net.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c8c1f4162486ba59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L19883)

  **Форма вызова [`redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L19883):**

  ```lm2
  db\redis\hiredis\redisNetWrite(input_c)
  ```

  **Реализация C:** [net.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-105)

  Источник: [net.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19878)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34fec9fb989d494c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L19874)

  **Форма вызова [`redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L19874):**

  ```lm2
  db\redis\hiredis\redisSetTcpNoDelay(input_c)
  ```

  **Реализация C:** [net.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-255)

  Источник: [net.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:19845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_45f0944409996f9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17149)

  **Форма вызова [`redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L17149):**

  ```lm2
  db\redis\hiredis\redis_source_add_write(input_data)
  ```

  **Реализация в заголовке:** [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  Источник: [glib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_4add2314b4811bfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L19671)

  **Форма вызова [`redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L19671):**

  ```lm2
  db\redis\hiredis\redis_source_check(input_source)
  ```

  **Реализация в заголовке:** [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19665)

  Источник: [glib.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19665)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d79dc39de175364d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17154)

  **Форма вызова [`redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L17154):**

  ```lm2
  db\redis\hiredis\redis_source_cleanup(input_data)
  ```

  **Реализация в заголовке:** [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  Источник: [glib.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_34b877c2c0ab18a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17164)

  **Форма вызова [`redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L17164):**

  ```lm2
  db\redis\hiredis\redis_source_del_write(input_data)
  ```

  **Реализация в заголовке:** [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  Источник: [glib.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:17140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c447784ef3bbdf40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L17738)

  **Форма вызова [`redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L17738):**

  ```lm2
  db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
  ```

  **Реализация в заголовке:** [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17727)

  Источник: [glib.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17727)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_d6ba2717bf01f030).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L19680)

  **Форма вызова [`redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L19680):**

  ```lm2
  db\redis\hiredis\redis_source_finalize(input_source)
  ```

  **Реализация в заголовке:** [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:19675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19675)

  Источник: [glib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:19675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19675)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_058192825da3ede6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L19794)

  **Форма вызова [`redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L19794):**

  ```lm2
  db\redis\hiredis\redis_source_new(input_ac)
  ```

  **Реализация в заголовке:** [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19789)

  Источник: [glib.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19789)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_ff9f3f142ed2ba79).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L17751)

  **Форма вызова [`redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L17751):**

  ```lm2
  db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
  ```

  **Реализация в заголовке:** [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:17743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17743)

  Источник: [glib.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:17743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17743)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_93d55d746da9d125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L16906)

  **Форма вызова [`win32_close`](../../docs/core_catalog/bindings/db.lm2#L16906):**

  ```lm2
  db\redis\hiredis\win32_close(input_fd)
  ```

  **Реализация C:** [sockcompat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-240)

  Источник: [sockcompat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16901)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_a7762eb72fa5f09e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17227)

  **Форма вызова [`win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L17227):**

  ```lm2
  db\redis\hiredis\win32_gai_strerror(input_errcode)
  ```

  **Реализация C:** [sockcompat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-134)

  Источник: [sockcompat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:17222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17222)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6a67ff95e916f58c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17413)

  Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

  **Форма вызова [`win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L17413):**

  ```lm2
  db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
  ```

  **Реализация C:** [sockcompat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-115)

  Источник: [sockcompat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:17400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17400) · [sockcompat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:17400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17400)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_5101ecdadc8fa69f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17321)

  **Форма вызова [`win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L17321):**

  ```lm2
  db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [sockcompat.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-198)

  Источник: [sockcompat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:17308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17308)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3b181a98bef1d52c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17374)

  **Форма вызова [`win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L17374):**

  ```lm2
  db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
  ```

  **Реализация C:** [sockcompat.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-165)

  Источник: [sockcompat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:17365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17365)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_c7627eb20901d8dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17339)

  **Форма вызова [`win32_recv`](../../docs/core_catalog/bindings/db.lm2#L17339):**

  ```lm2
  db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
  ```

  **Реализация C:** [sockcompat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-246)

  Источник: [sockcompat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:17326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17326)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_fec60fdb93692e5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17285)

  **Форма вызова [`win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L17285):**

  ```lm2
  db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
  ```

  **Реализация C:** [sockcompat.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-264)

  Источник: [sockcompat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:17277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_6cafc390fc89a60a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L17272)

  **Форма вызова [`win32_send`](../../docs/core_catalog/bindings/db.lm2#L17272):**

  ```lm2
  db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
  ```

  **Реализация C:** [sockcompat.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-252)

  Источник: [sockcompat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17260)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_3494eb43032b7283).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17303)

  **Форма вызова [`win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L17303):**

  ```lm2
  db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [sockcompat.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-227)

  Источник: [sockcompat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:17290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17290)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_397aa8afc2818807).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17218)

  **Форма вызова [`win32_socket`](../../docs/core_catalog/bindings/db.lm2#L17218):**

  ```lm2
  db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
  ```

  **Реализация C:** [sockcompat.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-153)

  Источник: [sockcompat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17209)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_hiredis.ru.md#method-capi_65f8b3864284898b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

[Все группы операторов](../operators.ru.md)
