# Сетевые события

Сетевые события — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Цикл событий ожидает готовности сокетов, таймеров и сигналов и вызывает назначенные обработчики. База событий удерживает регистрации; приложение добавляет события, запускает цикл и удаляет регистрации перед освобождением их данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10293) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9836) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Цикл событий и регистрация обработчиков](net-event--loop.ru.md) | 134 |
| [Буферы и потоковый ввод-вывод](net-event--buffers.ru.md) | 123 |
| [Разрешение имён](net-event--dns.ru.md) | 61 |
| [HTTP-серверы и запросы](net-event--http.ru.md) | 107 |

## Содержание

- [Приём соединений](#purpose-listeners)
- [Таймеры и время ожидания](#purpose-timers)
- [Сигналы](#purpose-signals)
- [Удалённые вызовы RPC](#purpose-rpc)

<a id="purpose-listeners"></a>
## Приём соединений

Listener следит за входящими подключениями и передаёт принятое соединение обработчику.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`lev` — listener. `cb` и `arg` задают callback нового соединения и его user data; `errorcb` обрабатывает ошибку listener. Enable/disable получает только lev.

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L16302)

  Прекратите прослушивание соединений на evconnlistener.

  **Форма вызова [`evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L16302):**

  ```lm2
  net\event\libevent\evconnlistener_disable(input_lev)
  ```

  **Реализация C:** [listener.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-307)

  Источник: [listener.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:16296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16296) · [listener.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-167) · [Адаптер LMX: net.lm2:16296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16296)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9dbdf34711134aa9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L16308)

  Повторно включите evconnlistener, который был отключен.

  **Форма вызова [`evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L16308):**

  ```lm2
  net\event\libevent\evconnlistener_enable(input_lev)
  ```

  <a id="worked-capi_b5d470def06317ef"></a>
  **Пример на LMX · `evconnlistener_enable`**

  Сверим ответ `evconnlistener_enable` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\event\libevent\evconnlistener_enable(lev)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [listener.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-293)

  Источник: [listener.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-158) · [Адаптер LMX: net.lm2:16296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16296) · [listener.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:16296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16296)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b5d470def06317ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L13406)

  Измените callback прослушивателя на cb, а его user_data на arg.

  **Форма вызова [`evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L13406):**

  ```lm2
  net\event\libevent\evconnlistener_set_cb(input_lev input_cb input_arg)
  ```

  **Реализация C:** [listener.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-370)

  Источник: [listener.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13397) · [listener.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-180) · [Адаптер LMX: net.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13397)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_80573c199290c681).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L13418)

  Установите callback ошибки evconnlistener.

  **Форма вызова [`evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L13418):**

  ```lm2
  net\event\libevent\evconnlistener_set_error_cb(input_lev input_errorcb)
  ```

  **Реализация C:** [listener.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-385)

  Источник: [listener.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-183) · [Адаптер LMX: net.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13411) · [listener.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13411)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a43d430d05ffdc5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`lev` — освобождаемый listener. `sock` — закрываемый сокет либо сокет, для которого включают закрытие при exec.

- [`net\event\evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L16327)

  Отключите и освободите evconnlistener.

  **Форма вызова [`evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L16327):**

  ```lm2
  net\event\libevent\evconnlistener_free(input_lev)
  ```

  **Реализация C:** [listener.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-270)

  Источник: [listener.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-153) · [Адаптер LMX: net.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16322) · [listener.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16322)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bd4cc8834e9ca45a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L11361)

  Выполните специфичный для платформы вызов, необходимый для закрытия socket, возвращаемого функциейocket() или Accept().

  **Результат:** 0 в случае успеха (независимо от того, поддерживается операция или нет), -1 в случае сбоя

  **Форма вызова [`evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L11361):**

  ```lm2
  net\event\libevent\evutil_closesocket(input_sock)
  ```

  <a id="worked-capi_685c0cf74515b762"></a>
  **Пример на LMX · `evutil_closesocket`**

  Проверим, успешно ли завершился вызов `evutil_closesocket`.

  ```lm2
  int: status := net\event\libevent\evutil_closesocket(sock), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [evutil.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-455)

  Источник: [util.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-447) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-455) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_685c0cf74515b762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L11390)

  Выполняйте операции, специфичные для платформы, по мере необходимости, чтобы закрыть socket после успешного выполнения одной из function exec*().

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L11390):**

  ```lm2
  net\event\libevent\evutil_make_socket_closeonexec(input_sock)
  ```

  **Реализация C:** [evutil.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-420)

  Источник: [util.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-438) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-445) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8fb5e6ab3f842be2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`lev` выбирает listener для запроса его event base или сокета; `sock` — сокет, чей код ошибки требуется.

- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L16318)

  Возвращает связанный с evconnlistener event_base.

  **Форма вызова [`evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L16318):**

  ```lm2
  net\event\libevent\evconnlistener_get_base(input_lev)
  ```

  **Реализация C:** [listener.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-352)

  Источник: [listener.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-169) · [Адаптер LMX: net.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16312) · [listener.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-171) · [Адаптер LMX: net.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16312)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7194d1849c432b97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16292)

  Возвращает socket, который прослушивает evconnlistner.

  **Форма вызова [`evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16292):**

  ```lm2
  net\event\libevent\evconnlistener_get_fd(input_lev)
  ```

  **Реализация C:** [listener.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-334)

  Источник: [listener.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-173) · [Адаптер LMX: net.lm2:16286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16286) · [listener.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-175) · [Адаптер LMX: net.lm2:16286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16286)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ce52c2ea240c76f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L11411)

  Возвращает самую последнюю ошибку socket, произошедшую при Sock.

  **Форма вызова [`evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L11411):**

  ```lm2
  net\event\libevent\evutil_socket_geterror(input_sock)
  ```

  <a id="worked-capi_6777fe67208c8787"></a>
  **Пример на LMX · `evutil_socket_geterror`**

  Сверим ответ `evutil_socket_geterror` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\event\libevent\evutil_socket_geterror(sock)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [evutil.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-526)

  Источник: [util.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6777fe67208c8787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`base` обслуживает listener; `cb` получает соединения и `ptr` user data. New принимает готовый `fd`, new_bind — `sa` с размером `socklen`. `flags` и `backlog` задают режим и очередь подключения.

- [`net\event\evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L13815)

  Выделите новый object evconnlistener для прослушивания входящих соединений TCP по заданному file descriptor.

  **Форма вызова [`evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L13815):**

  ```lm2
  net\event\libevent\evconnlistener_new(input_base input_cb input_ptr input_flags input_backlog input_fd)
  ```

  <a id="worked-capi_73d6553b008a99e0"></a>
  **Пример на LMX · `evconnlistener_new`**

  Сохраним адрес, возвращённый `evconnlistener_new`, и проверим его перед обращением к данным.

  ```lm2
  @net\event\libevent\struct_evconnlistener: address := net\event\libevent\evconnlistener_new(base cb ptr flags backlog fd)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [listener.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-157)

  Источник: [listener.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:13796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13796) · [listener.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:13796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13796)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_73d6553b008a99e0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L13840)

  Выделите новый object evconnlistener для прослушивания входящих соединений TCP по заданному адресу.

  **Форма вызова [`evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L13840):**

  ```lm2
  net\event\libevent\evconnlistener_new_bind(input_base input_cb input_ptr input_flags input_backlog input_sa input_socklen)
  ```

  **Реализация C:** [listener.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-211)

  Источник: [listener.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13820) · [listener.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13820)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_27184447febf8ebe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `errcode` | Sock — настраиваемый сокет. Errcode преобразуется в текст ошибки. |
| `d`, `type`, `protocol`, `sv` | Socketpair создаёт пару сокетов семейства d, вида type и протокола protocol; sv получает два дескриптора. |

- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L11368)

  Установите параметр привязки socket только для ipv6, чтобы прослушиватель работал только в socket ipv6.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L11368):**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_ipv6only(input_sock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Согласно RFC3493 и большинству дистрибутивов Linux, значением по умолчанию для socket является работа в режиме отображения IPv4. В режиме сопоставления IPv4 невозможно связать один и тот же порт с разными обработчиками IPv4 и IPv6.

  </details>

  **Реализация C:** [evutil.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-395)

  Источник: [util.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-426) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-436) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f8e9b44e47313b35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L11375)

  Выполняйте операции, специфичные для платформы, чтобы сделать socket прослушивателя многоразовым.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L11375):**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_reuseable(input_sock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В частности, мы хотим быть уверены, что другая программа сможет связать этот адрес сразу после того, как мы закроем прослушиватель.

  Это отличается от интерпретации "reusable" в Windows, которая позволяет нескольким прослушивателям одновременно привязывать один и тот же адрес.

  </details>

  **Реализация C:** [evutil.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-366)

  Источник: [util.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-411) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9a64732187328f5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L11382)

  Выполните операции, специфичные для платформы, чтобы сделать порт прослушивателя многоразовым.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L11382):**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_reuseable_port(input_sock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В частности, мы хотим быть уверены, что несколько программ, которые также устанавливают один и тот же параметр socket, смогут связываться и прослушивать одновременно.

  Эта функция доступна только для Linux 3.9+.

  </details>

  **Реализация C:** [evutil.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-381)

  Источник: [util.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-413) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-424) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a5bc77ff4ae69835).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L11397)

  Выполняйте операции, специфичные для платформы, по мере необходимости, чтобы сделать socket неблокируемым.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L11397):**

  ```lm2
  net\event\libevent\evutil_make_socket_nonblocking(input_sock)
  ```

  <a id="worked-capi_43587dccae11997f"></a>
  **Пример на LMX · `evutil_make_socket_nonblocking`**

  Проверим, успешно ли завершился вызов `evutil_make_socket_nonblocking`.

  ```lm2
  int:
      status := net\event\libevent\evutil_make_socket_nonblocking(sock)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [evutil.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-319)

  Источник: [util.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-391) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-397) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_43587dccae11997f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L11405)

  Если возможно, выполняйте операции, специфичные для платформы, чтобы socket прослушивателя TCP откладывал вызовы Accept() до тех пор, пока не появятся данные для чтения.

  **Результат:** 0 в случае успеха (независимо от того, поддерживается операция или нет), -1 в случае сбоя

  **Форма вызова [`evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L11405):**

  ```lm2
  net\event\libevent\evutil_make_tcp_listen_socket_deferred(input_sock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не все платформы поддерживают это.  Вы не хотите делать это для каждого socket прослушивателя: только те, которые реализуют протокол, по которому клиент передает данные до того, как серверу потребуется ответить.

  </details>

  **Реализация C:** [evutil.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-406)

  Источник: [util.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-458) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354) · [util.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:11354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3cad4869ac051a72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L11454)

  Преобразуйте ошибку socket в string.

  **Форма вызова [`evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L11454):**

  ```lm2
  net\event\libevent\evutil_socket_error_to_string(input_errcode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эквивалентно strerror, но для ошибок socket Windows.

  </details>

  **Реализация C:** [evutil.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1758)

  Источник: [evutil.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1756) · [util.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-481) · [Адаптер LMX: net.lm2:11448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11448)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_104a259a0f8c50d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L11863)

  Создайте два новых socket, соединенных друг с другом.

  **Форма вызова [`evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L11863):**

  ```lm2
  net\event\libevent\evutil_socketpair(input_d input_type input_protocol input_sv)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В Unix это просто вызывает функцию socketpair().  В Windows используется сетевой интерфейс обратной связи на 127.0.0.1, , и поддерживается только AF_INET,SOCK_STREAM a.

  (Это может привести к сбою на некоторых хостах Windows, где программное обеспечение брандмауэра хитро решило не дать 127.0.0.1  разговаривать самому с собой.)

  parameter и return value такие же, как для сокетной пары().

  </details>

  **Реализация C:** [evutil.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-203)

  Источник: [util.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-378) · [Адаптер LMX: net.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11853) · [util.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11853)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0bf5b85169b3abda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

<a id="purpose-timers"></a>
## Таймеры и время ожидания

Срок ожидания определяет следующий вызов обработчика или завершение ожидающей операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `f`, `s`, `for_read` | APR ожидает готовности файла f либо сокета s; for_read выбирает чтение или запись. |
| `base`, `duration`, `ev`, `timer`, `tp` | Base — цикл событий. Duration задаёт общий timeout в timeval; ev выбирает снимаемый таймер. Gettime записывает монотонное время в tp, используя base либо timer. |
| `evbuf`, `tag`, `tv`, `need_tag`, `ptv` | Marshal добавляет tv в evbuf под tag; unmarshal ожидает need_tag и записывает значение времени в ptv. |

- [`net\event\wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L9995)

  Подождите, пока произойдет IO или истечет timeout.

  **Результат:** APR_TIMEUP, если у нас закончится время.

  **Форма вызова [`apr_wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L9995):**

  ```lm2
  net\event\apr\wait_for_io_or_timeout(input_f input_s input_for_read)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Единственный случай, когда мы не используем wait_for_io_or_timeout, — это BeOS до BONE, поэтому этой проверки должно быть достаточно и проще.

  </details>

  **Реализация C — варианты исходников:** [waitio.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=ru#line-39) · [waitio.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=ru#line-68)

  Источник: [waitio.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=ru#line-23) · [apr_support.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_support.h&lang=ru#line-39) · [Адаптер LMX: net.lm2:9983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7394fa4c6174db2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L14091)

  Подготовьте event_base для использования большого количества timeout одинаковой продолжительности.

  **Форма вызова [`event_base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L14091):**

  ```lm2
  net\event\libevent\base_init_common_timeout(input_base input_duration)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм планирования Libevent по умолчанию оптимизирован для использования большого количества timeout с более или менее случайным распределением их длительности.  Но если у вас большое количество timeout одинаковой продолжительности (например, если у вас есть большое количество соединений, у которых timeout составляет 10 секунды), то вы можете улучшить производительность Libevent, сообщив об этом Libevent.

  Для этого вызовем эту function с общей длительностью.  Он вернет pointer на другое непрозрачное значение timeout.  (Не зависьте от его фактического содержимого!) Когда вы используете это значение timeout в event_add(), Libevent будет планировать событие более эффективно.

  (Эта оптимизация, вероятно, не будет иметь смысла, пока у вас не будут тысячи или десятки тысяч событий с одинаковым timeout.)

  </details>

  **Реализация C:** [event.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1501)

  Источник: [event.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1492) · [Адаптер LMX: net.lm2:14083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14083) · [event.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1512) · [Адаптер LMX: net.lm2:14083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14083)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4fef9bfbb6a0040c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L14197)

  Запросите текущее монотонное время у таймера для структуры event_base.

  **Форма вызова [`event_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L14197):**

  ```lm2
  net\event\libevent\gettime_monotonic(input_base input_tp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите монотонное время для этого таймера event_base.

  </details>

  **Реализация C:** [event.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1090)

  Источник: [event.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1088) · [event.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:14189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14189)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eee68f0be5c6c451).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\remove_timer`](../../docs/core_catalog/bindings/net.lm2#L16465)

  Удалите таймер из ожидающего события, не удаляя само событие.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_remove_timer`](../../docs/core_catalog/bindings/net.lm2#L16465):**

  ```lm2
  net\event\libevent\remove_timer(input_ev)
  ```

  <a id="worked-capi_49cb31e91471149a"></a>
  **Пример на LMX · `event_remove_timer`**

  Проверим, успешно ли завершился вызов `remove_timer`.

  ```lm2
  int: status := net\event\libevent\remove_timer(ev), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если у события есть запланированный timeout, эта function отменяет его планирование, но в противном случае оставляет событие ожидающим.

  </details>

  **Реализация C:** [event.c:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2588)

  Источник: [event.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1235) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444) · [event.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1245) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_49cb31e91471149a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L12895)

  **Форма вызова [`evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L12895):**

  ```lm2
  net\event\libevent\evtag_marshal_timeval(input_evbuf input_tag input_tv)
  ```

  **Реализация C:** [event_tagging.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-312)

  Источник: [tag.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:12887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12887)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4f43af7f4265b792).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L12883)

  **Форма вызова [`evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L12883):**

  ```lm2
  net\event\libevent\evtag_unmarshal_timeval(input_evbuf input_need_tag input_ptv)
  ```

  **Реализация C:** [event_tagging.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-585)

  Источник: [tag.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:12874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12874)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3cc3bd78dc3dd428).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L15355)

  Запросите текущее монотонное время из структуры evutil_monotonic_timer, ранее настроенной с помощью evutil_configure_monotonic_time(). Монотонное время гарантированно никогда не течет в обратном направлении, но оно не обязательно основано на эпохе или относительно какой-либо другой определенной точки. Используйте его для надежных измерений времени, прошедшего между событиями, даже если системное время может быть изменено.

  **Форма вызова [`evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L15355):**

  ```lm2
  net\event\libevent\evutil_gettime_monotonic(input_timer input_tp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Небезопасно использовать эту функцию для одного и того же таймера из нескольких thread.

  Запрос текущего монотонного времени

  </details>

  **Реализация C:** [evutil_time.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-289)

  Источник: [evutil_time.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-285) · [util.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-364) · [Адаптер LMX: net.lm2:15343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15343)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c8096affd41de0e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L16913)

  Освободите структуру evutil_monotonic_timer, выделенную с помощью evutil_monotonic_timer_new().

  **Форма вызова [`evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L16913):**

  ```lm2
  net\event\libevent\evutil_monotonic_timer_free(input_timer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите структуру evutil_monotonic_timer.

  </details>

  **Реализация C:** [evutil_time.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-268)

  Источник: [evutil_time.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-264) · [util.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-351) · [Адаптер LMX: net.lm2:16907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16907)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6a2a7b1ac1a381df).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L15588)

  Выделите новую структуру evutil_monotonic_timer для использования с function evutil_configure_monotonic_time() и evutil_gettime_monotonic(). Вы должны настроить таймер с помощью evutil_configure_monotonic_time() перед его использованием.

  **Форма вызова [`evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L15588):**

  ```lm2
  net\event\libevent\evutil_monotonic_timer_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделите новую структуру evutil_monotonic_timer.

  </details>

  **Реализация C:** [evutil_time.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-251)

  Источник: [evutil_time.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-247) · [util.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-343) · [Адаптер LMX: net.lm2:15580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15580)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_398bde009c88750d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

<a id="purpose-signals"></a>
## Сигналы

Регистрация связывает системный сигнал с обработкой внутри цикла событий.

`base` — цикл событий; `sig` — номер сигнала, для которого нужно активировать зарегистрированные события.

- [`net\event\base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L14004)

  Активирует все ожидающие сигналы с заданным номером сигнала

  **Форма вызова [`event_base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L14004):**

  ```lm2
  net\event\libevent\base_active_by_signal(input_base input_sig)
  ```

  <a id="worked-capi_62734ad1bcca81ce"></a>
  **Пример на LMX · `event_base_active_by_signal`**

  Посчитаем вызовы `base_active_by_signal` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\event\libevent\base_active_by_signal(base sig)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function активирует только ожидающие события.  События, которые не были добавлены, не станут активными.

  </details>

  **Реализация C:** [event.c:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3876)

  Источник: [event.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1575) · [Адаптер LMX: net.lm2:13997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13997) · [event.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1585) · [Адаптер LMX: net.lm2:13997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13997)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_62734ad1bcca81ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

<a id="purpose-rpc"></a>
## Удалённые вызовы RPC

Описание запроса связывает данные, сериализацию и обработчики отправки и ответа.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `vbase`, `pool`, `evcon`, `rpc`, `name`, `rpcname` | Base/vbase обслуживает RPC; pool хранит клиентские HTTP-соединения evcon. Name/rpcname выбирает процедуру, rpc содержит её описание. |
| `ctx`, `req`, `request`, `reply`, `res` | Request/reply — объекты запроса и ответа; ctx/req — управляющий объект вызова. Resume_request продолжает приостановленный вызов с результатом hook res. |
| `hook_type`, `cb`, `callback`, `cb_arg`, `cbarg`, `handle` | Hook_type выбирает этап hook; cb/callback получает событие с cb_arg/cbarg. Remove_hook получает handle, возвращённый add_hook. |
| `key`, `data`, `data_size` | Add_meta сохраняет данные hook под key; find_meta возвращает указатель через data. Data_size задаёт или возвращает их длину в байтах. |
| `req_new`, `req_new_arg`, `req_free`, `req_marshal`, `req_unmarshal`, `rpl_new`, `rpl_new_arg`, `rpl_free`, `rpl_clear`, `rpl_complete`, `rpl_marshal`, `rpl_unmarshal` | Парные req_*/rpl_* callbacks создают, кодируют, разбирают и освобождают объекты запроса/ответа. Req_new_arg/rpl_new_arg передаются их функциям создания; rpl_complete проверяет полноту ответа, rpl_clear очищает его перед разбором. |

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L11916)

  добавляет перехватчик обработки либо в базу RPC, либо в пул RPC

  **Результат:** ручка к крючку, чтобы его можно было снять позже

  **Форма вызова [`evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L11916):**

  ```lm2
  net\event\libevent\evrpc_add_hook(input_vbase input_hook_type input_cb input_cb_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если перехватчик возвращает TERMINATE, обработка прерывается. На CONTINUE запрос обрабатывается сразу после возврата перехватчика.  Если перехватчик возвращает PAUSE, обработка запроса останавливается до тех пор, пока не будет вызван evrpc_resume_request().

  function добавления возвращают handle, которые можно использовать для удаления перехватчиков.

  см.: evrpc_remove_hook()

  </details>

  **Реализация C:** [evrpc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-120)

  Источник: [rpc.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:11902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11902) · [rpc.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:11902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11902)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9d054cbf265d8a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L11879)

  добавляет метаданные в запрос

  **Форма вызова [`evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L11879):**

  ```lm2
  net\event\libevent\evrpc_hook_add_meta(input_ctx input_key input_data input_data_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  evrpc_hook_add_meta() позволяет перехватчикам добавлять метаданные в запрос. для клиентского запроса метаданные могут быть вставлены с помощью ловушки исходящего запроса и получены с помощью ловушки входящего запроса.

  Добавляет метаданные

  </details>

  **Реализация C:** [evrpc.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1029)

  Источник: [evrpc.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1027) · [rpc.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11868)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_10bb1a18e32c800a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L11897)

  извлекает метаданные, ранее связанные

  **Результат:** 0 в случае успеха или -1 в случае неудачи.

  **Форма вызова [`evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L11897):**

  ```lm2
  net\event\libevent\evrpc_hook_find_meta(input_ctx input_key input_data input_data_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  evrpc_hook_find_meta() можно использовать для получения метаданных, связанных с запросом предыдущего перехватчика.

  </details>

  **Реализация C:** [evrpc.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1052)

  Источник: [rpc.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:11884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11884) · [rpc.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-565) · [Адаптер LMX: net.lm2:11884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11884)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1f31252cafc16a73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L16881)

  Выполняет запрос RPC на основе предоставленного context.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L16881):**

  ```lm2
  net\event\libevent\evrpc_make_request(input_ctx)
  ```

  <a id="worked-capi_966dce0f7cbcc8fa"></a>
  **Пример на LMX · `evrpc_make_request`**

  Проверим, успешно ли завершился вызов `evrpc_make_request`.

  ```lm2
  int: status := net\event\libevent\evrpc_make_request(ctx), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function низкого уровня, и ее не следует использовать напрямую, если не предоставлен пользовательский object context.  Вместо этого используйте EVRPC_MAKE_REQUEST().

  см.: EVRPC_MAKE_REQUEST(), EVRPC_MAKE_CTX()

  </details>

  **Реализация C:** [evrpc.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-800)

  Источник: [rpc.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:16874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16874) · [rpc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-402) · [Адаптер LMX: net.lm2:16874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16874)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_966dce0f7cbcc8fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L15249)

  вместо этого используйте EVRPC_GENERATE

  **Форма вызова [`evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L15249):**

  ```lm2
  net\event\libevent\evrpc_make_request_ctx(input_pool input_request input_reply input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal input_cb input_cbarg)
  ```

  **Реализация C:** [evrpc.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-823)

  Источник: [rpc.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-194) · [Адаптер LMX: net.lm2:15225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15225) · [rpc.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-196) · [Адаптер LMX: net.lm2:15225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15225)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_74bfa353d112b583).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L15290)

  Добавляет соединение, по которому RPC может быть отправлен в пул.

  **Форма вызова [`evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L15290):**

  ```lm2
  net\event\libevent\evrpc_pool_add_connection(input_pool input_evcon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object соединения должен быть создан заново.

  Добавьте подключение к пулу RPC.   Запрос, запланированный в пуле, может использовать любое доступное соединение.

  </details>

  **Реализация C:** [evrpc.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-580)

  Источник: [evrpc.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-574) · [rpc.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-425) · [Адаптер LMX: net.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15283)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7e3d8ed5f2a1b849).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L15297)

  Удаляет соединение из пула.

  **Форма вызова [`evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L15297):**

  ```lm2
  net\event\libevent\evrpc_pool_remove_connection(input_pool input_evcon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object соединения должен быть создан заново.

  </details>

  **Реализация C:** [evrpc.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-613)

  Источник: [rpc.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15283) · [rpc.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-446) · [Адаптер LMX: net.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15283)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b49e1c150cf6c452).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L15186)

  function для регистрации универсального RPC с базой RPC.

  **Форма вызова [`evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L15186):**

  ```lm2
  net\event\libevent\evrpc_register_generic(input_base input_name input_callback input_cbarg input_req_new input_req_new_arg input_req_free input_req_unmarshal input_rpl_new input_rpl_new_arg input_rpl_free input_rpl_complete input_rpl_marshal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не вызывайте эту function напрямую, вместо этого используйте EVRPC_REGISTER().

  см.: EVRPC_REGISTER()

  </details>

  **Реализация C:** [evrpc.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1132)

  Источник: [rpc.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:15152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15152) · [rpc.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-603) · [Адаптер LMX: net.lm2:15152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15152)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0a99ff060da2fda4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L15205)

  function низкого уровня для регистрации RPC на сервере.

  **Форма вызова [`evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L15205):**

  ```lm2
  net\event\libevent\evrpc_register_rpc(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого используйте EVRPC_REGISTER().

  см.: EVRPC_REGISTER()

  </details>

  **Реализация C:** [evrpc.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-228)

  Источник: [rpc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15191) · [rpc.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15191)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0d9a3d9aa3b672e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L11932)

  удаляет ранее добавленный хук

  **Результат:** 1 в случае успеха или 0 в случае неудачи.

  **Форма вызова [`evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L11932):**

  ```lm2
  net\event\libevent\evrpc_remove_hook(input_vbase input_hook_type input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удалите крючок, указанный в handle

  см.: evrpc_add_hook()

  </details>

  **Реализация C:** [evrpc.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-169)

  Источник: [evrpc.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-164) · [rpc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-518) · [Адаптер LMX: net.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11921)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f0424a84af0bb09d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L16869)

  завершает ответ сервера на запрос RPC

  **Форма вызова [`evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L16869):**

  ```lm2
  net\event\libevent\evrpc_request_done(input_req)
  ```

  **Реализация C:** [evrpc.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-404)

  Источник: [rpc.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-265) · [Адаптер LMX: net.lm2:16864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16864) · [rpc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-267) · [Адаптер LMX: net.lm2:16864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16864)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2b4cd00482f56b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L11946)

  возобновить приостановленный запрос

  **Форма вызова [`evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L11946):**

  ```lm2
  net\event\libevent\evrpc_resume_request(input_vbase input_ctx input_res)
  ```

  **Реализация C:** [evrpc.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-779)

  Источник: [rpc.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11937) · [rpc.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11937)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_abc0d62a34f3ec1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L15278)

  function для отправки общего запроса RPC.

  **Форма вызова [`evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L15278):**

  ```lm2
  net\event\libevent\evrpc_send_request_generic(input_pool input_request input_reply input_cb input_cb_arg input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не вызывайте эту function напрямую, вместо этого используйте EVRPC_MAKE_REQUEST().

  см.: EVRPC_MAKE_REQUEST()

  </details>

  **Реализация C:** [evrpc.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1079)

  Источник: [rpc.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:15254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15254) · [rpc.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:15254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9acf5d0c583da2a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L15147)

  Отменяет регистрацию уже зарегистрированного RPC.

  **Результат:** -1 в случае ошибки или 0 в случае успеха.

  **Форма вызова [`evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L15147):**

  ```lm2
  net\event\libevent\evrpc_unregister_rpc(input_base input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: EVRPC_REGISTER()

  </details>

  **Реализация C:** [evrpc.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-250)

  Источник: [rpc.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-352) · [Адаптер LMX: net.lm2:15138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15138) · [rpc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-363) · [Адаптер LMX: net.lm2:15138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15138)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f7ace042b9701c90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`base` — освобождаемый RPC server; `pool` — освобождаемый пул клиентских RPC-соединений.

- [`net\event\evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L16834)

  Освобождает базу evrpc

  **Форма вызова [`evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L16834):**

  ```lm2
  net\event\libevent\evrpc_free(input_base)
  ```

  <a id="worked-capi_585cd8a103801b75"></a>
  **Пример на LMX · `evrpc_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\event\libevent\evrpc_free(base)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `evrpc_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На данный момент вы несете ответственность за то, чтобы никакие повторные процедуры не выполнялись.

  см.: evrpc_init

  </details>

  **Реализация C:** [evrpc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-93)

  Источник: [rpc.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-303) · [Адаптер LMX: net.lm2:16829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16829) · [rpc.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:16829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16829)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_585cd8a103801b75).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L16844)

  освобождает пул соединений RPC

  **Форма вызова [`evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L16844):**

  ```lm2
  net\event\libevent\evrpc_pool_free(input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evrpc_pool_new()

  </details>

  **Реализация C:** [evrpc.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-538)

  Источник: [rpc.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-417) · [Адаптер LMX: net.lm2:16839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16839) · [rpc.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-423) · [Адаптер LMX: net.lm2:16839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16839)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bbbedc411983d592).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`req` выбирает RPC-вызов для получения его request/reply. `ctx` выбирает hook для получения HTTP-соединения либо request wrapper для получения pool.

- [`net\event\evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L16854)

  **Форма вызова [`evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L16854):**

  ```lm2
  net\event\libevent\evrpc_get_reply(input_req)
  ```

  **Реализация C:** [evrpc.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-468)

  Источник: [rpc.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-273) · [Адаптер LMX: net.lm2:16849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16849)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_24d17f6a1e1a7a52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L16860)

  средства доступа для запроса и ответа

  **Форма вызова [`evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L16860):**

  ```lm2
  net\event\libevent\evrpc_get_request(input_req)
  ```

  **Реализация C:** [evrpc.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-462)

  Источник: [rpc.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-269) · [Адаптер LMX: net.lm2:16849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16849) · [rpc.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:16849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16849)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9fdb7246cbb76adb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L15651)

  возвращает object соединения, связанный с запросом

  **Результат:** pointer на object evhttp_connection или NULL, если произошла ошибка

  **Форма вызова [`evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L15651):**

  ```lm2
  net\event\libevent\evrpc_hook_get_connection(input_ctx)
  ```

  <a id="worked-capi_a984b15c8d7cbf8d"></a>
  **Пример на LMX · `evrpc_hook_get_connection`**

  Сохраним адрес, возвращённый `evrpc_hook_get_connection`, и проверим его перед обращением к данным.

  ```lm2
  @net\event\libevent\struct_evhttp_connection: address := net\event\libevent\evrpc_hook_get_connection(ctx)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [evrpc.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1072)

  Источник: [rpc.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-568) · [Адаптер LMX: net.lm2:15644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15644) · [rpc.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:15644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15644)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a984b15c8d7cbf8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L16892)

  средства доступа для неясных и недокументированных функций

  **Форма вызова [`evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L16892):**

  ```lm2
  net\event\libevent\evrpc_request_get_pool(input_ctx)
  ```

  **Реализация C:** [evrpc.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1152)

  Источник: [evrpc.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1150) · [rpc.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-611) · [Адаптер LMX: net.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16885)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_dae3e0961d4f59c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`server` — HTTP server, на котором создают RPC server; `base` — цикл событий нового клиентского RPC pool.

- [`net\event\evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L16632)

  Создает новую базу RPC, из которой можно получать запросы RPC.

  **Результат:** вновь выделенная структура evrpc_base или NULL, если произошла ошибка

  **Форма вызова [`evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L16632):**

  ```lm2
  net\event\libevent\evrpc_init(input_server)
  ```

  <a id="worked-capi_6b81032c41204fcf"></a>
  **Пример на LMX · `evrpc_init`**

  Сохраним адрес, возвращённый `evrpc_init`, и проверим его перед обращением к данным.

  ```lm2
  @net\event\libevent\struct_evrpc_base: address := net\event\libevent\evrpc_init(server)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evrpc_free()

  </details>

  **Реализация C:** [evrpc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-72)

  Источник: [rpc.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:16625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16625) · [rpc.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:16625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16625)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6b81032c41204fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L16578)

  создает пул соединений RPC

  **Результат:** вновь выделенный object структуры evrpc_pool или NULL, если произошла ошибка

  **Форма вызова [`evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L16578):**

  ```lm2
  net\event\libevent\evrpc_pool_new(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с пулом связано несколько соединений.
  Запросы RPC всегда выполняются через пул.

  см.: evrpc_pool_free()

  </details>

  **Реализация C:** [evrpc.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-508)

  Источник: [rpc.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-404) · [Адаптер LMX: net.lm2:16570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16570) · [rpc.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:16570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16570)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4ff2a7debf22c301).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pool`, `timeout_in_secs`, `ctx` | Pool — клиентский пул; timeout_in_secs задаёт timeout запросов в секундах. Set_pool связывает request wrapper ctx с pool. |
| `cb`, `cb_arg` | Cb получает status, request, reply и cb_arg при завершении вызова. |

- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L15220)

  Устанавливает timeout в секундах, по истечении которого запрос должен быть выполнен. Выполнение RPC полностью прерывается, если оно не завершится к тому времени. Установка timeout на 0 означает, что он никогда не истекает по timeout и ​​может использоваться для реализации RPC type callback.

  **Форма вызова [`evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L15220):**

  ```lm2
  net\event\libevent\evrpc_pool_set_timeout(input_pool input_timeout_in_secs)
  ```

  <a id="worked-capi_e49265ae8f42a141"></a>
  **Пример на LMX · `evrpc_pool_set_timeout`**

  Вызовем `evrpc_pool_set_timeout` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\event\libevent\evrpc_pool_set_timeout(pool timeout_in_secs)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любое соединение, уже находящееся в пуле, будет обновлено с использованием нового timeout.  Соединения, добавленные в пул после вызова set_timeout, получают timeout пула только в том случае, если для самого соединения не был установлен timeout.

  </details>

  **Реализация C:** [evrpc.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-620)

  Источник: [rpc.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-449) · [Адаптер LMX: net.lm2:15210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15210) · [rpc.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:15210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15210)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e49265ae8f42a141).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L15312)

  **Форма вызова [`evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L15312):**

  ```lm2
  net\event\libevent\evrpc_request_set_cb(input_ctx input_cb input_cb_arg)
  ```

  **Реализация C:** [evrpc.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1165)

  Источник: [rpc.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-618) · [Адаптер LMX: net.lm2:15302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15302)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0ce11ee461b67cb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L15324)

  **Форма вызова [`evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L15324):**

  ```lm2
  net\event\libevent\evrpc_request_set_pool(input_ctx input_pool)
  ```

  **Реализация C:** [evrpc.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1158)

  Источник: [rpc.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=ru#line-615) · [Адаптер LMX: net.lm2:15317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15317)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4d6e230c82bc12f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

[Все группы операторов](../operators.ru.md)
