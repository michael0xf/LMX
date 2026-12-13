# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Регистрация связывает источник события, условие готовности и callback. Один цикл может обслуживать много источников; остановка цикла завершает ожидание, а удаление события снимает конкретную регистрацию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10293) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9836) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

### Ожидание готовности

Регистрация задаёт набор наблюдаемых источников; ожидание возвращает готовые события.

| Аргументы | Назначение и применение |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll проверяет numsock элементов aprset; nsds получает число готовых дескрипторов. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create возвращает pollcb/pollset ёмкостью size элементов, используя pool p. Flags/method выбирает возможности и backend; descriptor задаёт добавляемый или удаляемый дескриптор. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout — ожидание в микросекундах. Pollcb вызывает func с baton для готовых дескрипторов; pollset_poll возвращает их массив через descriptors и количество через num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L10064)

  Опрос descriptor в structure опроса. Число сигнализированных descriptor возвращается в третьем argument. Это блокирующий вызов, и он не вернется до тех пор, пока не будет сигнализирован descriptor или не истечет timeout. field rtnevents в array apr_pollfd_t будет заполнено только в том случае, если return value равно APR_SUCCESS.

  **Форма вызова [`apr_poll`](../../docs/core_catalog/bindings/net.lm2#L10064):**

  ```lm2
  net\event\apr\poll(input_aprset input_numsock input_nsds input_timeout)
  ```

  **Реализация C — варианты исходников:** [os2/poll.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpoll.c&lang=ru#line-21) · [unix/poll.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpoll.c&lang=ru#line-71) · [select.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fselect.c&lang=ru#line-32)

  Источник: [apr_poll.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10047) · [apr_poll.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fbbcb3cf99ab7549).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10207)

  Верните печатное представление method опроса по умолчанию (APR_POLLSET_DEFAULT).

  **Форма вызова [`apr_poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10207):**

  ```lm2
  net\event\apr\poll_method_defname()
  ```

  **Реализация C — варианты исходников:** [os2/pollset.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-311) · [unix/pollset.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-191)

  Источник: [apr_poll.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-310) · [Адаптер LMX: net.lm2:10201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10201) · [apr_poll.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:10201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_565872ba9edffc6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10033)

  Добавьте descriptor socket или файла в pollcb. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data всякий раз, когда этот descriptor сигнализируется в apr_pollcb_poll(). В отличие от apr_pollset API, , descriptor не копируется, и пользователи должны сохранить memory, используемую descriptor, так как из apr_pollcb_poll им будет возвращен тот же pointer.

  **Форма вызова [`apr_pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10033):**

  ```lm2
  net\event\apr\pollcb_add(input_pollcb input_descriptor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте descriptor socket или файла в pollcb. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data всякий раз, когда этот descriptor сигнализируется в apr_pollcb_poll(). В отличие от apr_pollset API, , descriptor не копируется, и пользователи должны сохранить memory, используемую descriptor, так как из apr_pollcb_poll им будет возвращен тот же pointer.

  Не добавляйте один и тот же descriptor socket или файла в один и тот же pollcb несколько раз, даже если запрошенные события различаются для разных вызовов apr_pollcb_add(). Если события, представляющие интерес для descriptor, изменяются, необходимо сначала удалить descriptor из pollcb с помощью apr_pollcb_remove(), а затем добавить его снова, указав все запрошенные события.

  </details>

  **Реализация C:** [pollcb.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-192)

  Источник: [apr_poll.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022) · [apr_poll.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-378) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5d33fd3aa0ac3aba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10132)

  Настройка object pollcb Если flags содержит APR_POLLSET_WAKEABLE, тогда создается pollcb с дополнительным внутренним object канала, используемым для вызова apr_pollcb_wakeup(). Фактический размер pollcb в этом случае равен `size` + 1. Pollcb и поддерживается только на некоторых платформах; вызов apr_pollcb_create() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  **Форма вызова [`apr_pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10132):**

  ```lm2
  net\event\apr\pollcb_create(input_pollcb input_size input_p input_flags)
  ```

  **Реализация C:** [pollcb.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-183)

  Источник: [apr_poll.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10117) · [apr_poll.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_848f4f22b877663a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10154)

  Настройка object pollcb Если flags содержит APR_POLLSET_WAKEABLE, тогда создается pollcb с дополнительным внутренним object канала, используемым для вызова apr_pollcb_wakeup(). Фактический размер pollcb в этом случае равен `size` + 1. Pollcb и поддерживается только на некоторых платформах; вызов apr_pollcb_create_ex() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  **Форма вызова [`apr_pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10154):**

  ```lm2
  net\event\apr\pollcb_create_ex(input_pollcb input_size input_p input_flags input_method)
  ```

  **Реализация C:** [pollcb.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-90)

  Источник: [apr_poll.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:10137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10137) · [apr_poll.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-355) · [Адаптер LMX: net.lm2:10137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0185c22b8fd3ccd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10229)

  Верните печатное представление method pollcb.

  **Форма вызова [`apr_pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10229):**

  ```lm2
  net\event\apr\pollcb_method_name(input_pollcb)
  ```

  **Реализация C:** [pollcb.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-221)

  Источник: [apr_poll.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-433) · [Адаптер LMX: net.lm2:10223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10223) · [apr_poll.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:10223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1cec3b7b8348c78f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10017)

  Блокировка активности descriptor(ов) в pollcb. О нескольких сигнализированных условиях для одного и того же descriptor можно сообщить в одном или нескольких вызовах callback, в зависимости от реализации. APR_EINTR будет возвращен, если набор опросов был создан с помощью APR_POLLSET_WAKEABLE и apr_pollcb_wakeup() был вызван во время ожидания активности.

  **Форма вызова [`apr_pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10017):**

  ```lm2
  net\event\apr\pollcb_poll(input_pollcb input_timeout input_func input_baton)
  ```

  **Реализация C:** [pollcb.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-205)

  Источник: [apr_poll.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-403) · [Адаптер LMX: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10000) · [apr_poll.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-420) · [Адаптер LMX: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a890da2b8f3e6d30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10042)

  Удалить descriptor из pollcb. Если descriptor не найден, возвращается APR_NOTFOUND. apr_pollcb_remove() нельзя использовать для удаления подмножества запрошенных событий для descriptor. field reqevents в parameter apr_pollfd_t должно содержать то же значение при удалении, что и при добавлении.

  **Форма вызова [`apr_pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10042):**

  ```lm2
  net\event\apr\pollcb_remove(input_pollcb input_descriptor)
  ```

  **Реализация C:** [pollcb.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-198)

  Источник: [apr_poll.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022) · [apr_poll.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-389) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_612dda35d37ee29b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10219)

  Прервите заблокированный вызов apr_pollcb_poll(). Если pollcb не был создан с помощью APR_POLLSET_WAKEABLE, return value — APR_EINIT.

  **Форма вызова [`apr_pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10219):**

  ```lm2
  net\event\apr\pollcb_wakeup(input_pollcb)
  ```

  <a id="worked-capi_8693b60fab130aa4"></a>
  **Пример на LMX · `apr_pollcb_wakeup`**

  Вызовем `pollcb_wakeup` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\event\apr\apr_status_t: observed := net\event\apr\pollcb_wakeup(pollcb)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [pollcb.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollcb.c&lang=ru#line-213)

  Источник: [apr_poll.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-425) · [Адаптер LMX: net.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10212) · [apr_poll.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8693b60fab130aa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10102)

  Добавьте descriptor socket или файла в набор опросов. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data каждый раз, когда этот descriptor сигнализируется в apr_pollset_poll().

  **Форма вызова [`apr_pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10102):**

  ```lm2
  net\event\apr\pollset_add(input_pollset input_descriptor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте descriptor socket или файла в набор опросов. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data каждый раз, когда этот descriptor сигнализируется в apr_pollset_poll().

  Если набор опросов был создан с помощью APR_POLLSET_THREADSAFE и thread T1 заблокирован при вызове apr_pollset_poll() для этого же набора опросов, который модифицируется с помощью apr_pollset_add() в thread T2, текущий выполняющийся вызов apr_pollset_poll() в T1 либо: (1) автоматически включит вновь добавленный descriptor в набор просматриваемых descriptor, либо (2) немедленно вернется с APR_EINTR. Опция (1) рекомендуется, но опция (2) разрешена для реализаций, где опция (1) невозможна или непрактична.

  Если набор опросов был создан с помощью APR_POLLSET_NOCOPY, structure apr_pollfd_t, на которую ссылается descriptor, не будет скопирована и должна иметь lifetime, по крайней мере, такое же, как и набор опросов. Не добавляйте один и тот же descriptor socket или файла в один и тот же набор опросов несколько раз, даже если запрошенные события различаются для разных вызовов apr_pollset_add().

  Если события, представляющие интерес для descriptor, изменяются, необходимо сначала удалить descriptor из набора опросов с помощью apr_pollset_remove(), а затем добавить его снова, указав все запрошенные события.

  </details>

  **Реализация C — варианты исходников:** [os2/pollset.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-118) · [unix/pollset.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-229)

  Источник: [apr_poll.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-203) · [Адаптер LMX: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10091) · [apr_poll.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_404ae28788c9ec88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10174)

  Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  **Форма вызова [`apr_pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10174):**

  ```lm2
  net\event\apr\pollset_create(input_pollset input_size input_p input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  Если flags содержит APR_POLLSET_WAKEABLE, то создается набор опросов с дополнительным внутренним object канала, используемым для вызова apr_pollset_wakeup(). Фактический размер набора опросов в этом случае равен `size` + 1. . Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create() завершится ошибкой с APR_ENOTIMPL на платформах, где он не поддерживается.

  Если flags содержит APR_POLLSET_NOCOPY, то structure apr_pollfd_t, переданные в apr_pollset_add(), не копируются и должны иметь lifetime, по крайней мере, такое же, как и набор опросов. Некоторые method опроса (включая APR_POLLSET_KQUEUE, APR_POLLSET_PORT,  и APR_POLLSET_EPOLL) не имеют фиксированного ограничения на размер набора опросов. Для этих method parameter size управляет максимальным количеством descriptor, которые будут возвращены одним вызовом apr_pollset_poll().

  </details>

  **Реализация C — варианты исходников:** [os2/pollset.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-43) · [unix/pollset.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-202)

  Источник: [apr_poll.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:10159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10159) · [apr_poll.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-154) · [Адаптер LMX: net.lm2:10159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6f73288fc413dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10197)

  Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create_ex() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  **Форма вызова [`apr_pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10197):**

  ```lm2
  net\event\apr\pollset_create_ex(input_pollset input_size input_p input_flags input_method)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create_ex() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

  Если flags содержит APR_POLLSET_WAKEABLE, то создается набор опросов с дополнительным внутренним object канала, используемым для вызова apr_pollset_wakeup(). Фактический размер набора опросов в этом случае равен размеру + 1. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create_ex() завершится ошибкой с APR_ENOTIMPL на платформах, где он не поддерживается.

  Если flags содержит APR_POLLSET_NOCOPY, то structure apr_pollfd_t, переданные в apr_pollset_add(), не копируются и должны иметь lifetime, по крайней мере, такое же, как и набор опросов. Некоторые method опроса (включая APR_POLLSET_KQUEUE, APR_POLLSET_PORT,  и APR_POLLSET_EPOLL) не имеют фиксированного ограничения на размер набора опросов. Для этих method parameter размера контролирует максимальное количество descriptor, которые будут возвращены одним вызовом apr_pollset_poll().

  </details>

  **Реализация C — варианты исходников:** [os2/pollset.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-92) · [unix/pollset.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-101)

  Источник: [apr_poll.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10179) · [apr_poll.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-191) · [Адаптер LMX: net.lm2:10179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7543601591e1a4f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10240)

  Уничтожить object опроса

  **Форма вызова [`apr_pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10240):**

  ```lm2
  net\event\apr\pollset_destroy(input_pollset)
  ```

  **Реализация C — варианты исходников:** [os2/pollset.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-108) · [unix/pollset.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-211)

  Источник: [apr_poll.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-197) · [Адаптер LMX: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10234) · [apr_poll.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2943a4e815559b68).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10257)

  Возвращает печатное представление method опроса.

  **Форма вызова [`apr_pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10257):**

  ```lm2
  net\event\apr\pollset_method_name(input_pollset)
  ```

  **Реализация C — варианты исходников:** [os2/pollset.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-318) · [unix/pollset.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-186)

  Источник: [apr_poll.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:10251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10251) · [apr_poll.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:10251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_93bf8456bc63757f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10086)

  Блокировка активности descriptor(ов) в наборе опросов APR_EINTR будет возвращена, если набор опросов был создан с помощью APR_POLLSET_WAKEABLE, apr_pollset_wakeup() , был вызван во время ожидания активности, и во время пробуждающего вызова не было никаких сигнальных descriptor. О нескольких сигнализированных условиях для одного и того же descriptor можно сообщить в одной или нескольких возвращаемых structure apr_pollfd_t, в зависимости от реализации.

  **Форма вызова [`apr_pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10086):**

  ```lm2
  net\event\apr\pollset_poll(input_pollset input_timeout input_num input_descriptors)
  ```

  **Реализация C — варианты исходников:** [os2/pollset.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-206) · [unix/pollset.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-241)

  Источник: [apr_poll.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-253) · [Адаптер LMX: net.lm2:10069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10069) · [apr_poll.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:10069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_860d9c2027098f28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10112)

  Удаление descriptor из набора опросов. Если descriptor не найден, возвращается APR_NOTFOUND. Если набор опросов был создан с помощью APR_POLLSET_THREADSAFE и thread T1 заблокирован при вызове apr_pollset_poll() для этого же набора опросов, который модифицируется с помощью apr_pollset_remove() в thread T2, текущий выполняющийся вызов apr_pollset_poll() в T1 либо: (1) автоматически исключит вновь добавленный descriptor из набора descriptor, которые он просматривает, либо (2) немедленно вернется с APR_EINTR.

  **Форма вызова [`apr_pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10112):**

  ```lm2
  net\event\apr\pollset_remove(input_pollset input_descriptor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удаление descriptor из набора опросов. Если descriptor не найден, возвращается APR_NOTFOUND. Если набор опросов был создан с помощью APR_POLLSET_THREADSAFE и thread T1 заблокирован при вызове apr_pollset_poll() для этого же набора опросов, который модифицируется с помощью apr_pollset_remove() в thread T2, текущий выполняющийся вызов apr_pollset_poll() в T1 либо: (1) автоматически исключит вновь добавленный descriptor из набора descriptor, которые он просматривает, либо (2) немедленно вернется с APR_EINTR.

  Опция (1) рекомендуется, но опция (2) разрешена для реализаций, где опция (1) невозможна или непрактична. apr_pollset_remove() нельзя использовать для удаления подмножества запрошенных событий для descriptor. field reqevents в parameter apr_pollfd_t должно содержать то же значение при удалении, что и при добавлении.

  </details>

  **Реализация C — варианты исходников:** [os2/pollset.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-138) · [unix/pollset.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-235)

  Источник: [apr_poll.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-232) · [Адаптер LMX: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10091) · [apr_poll.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-250) · [Адаптер LMX: net.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66ebe91fdc60e200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10247)

  Прервите заблокированный вызов apr_pollset_poll(). Если набор опросов не был создан с помощью APR_POLLSET_WAKEABLE, return value — APR_EINIT.

  **Форма вызова [`apr_pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10247):**

  ```lm2
  net\event\apr\pollset_wakeup(input_pollset)
  ```

  **Реализация C — варианты исходников:** [os2/pollset.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Fos2%2Fpollset.c&lang=ru#line-299) · [unix/pollset.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpoll%2Funix%2Fpollset.c&lang=ru#line-221)

  Источник: [apr_poll.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10234) · [apr_poll.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_poll.h&lang=ru#line-282) · [Адаптер LMX: net.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2cd60cd48fc85d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Регистрация и выполнение событий

Событие связывает источник с обработчиком и базой, в которой оно обслуживается.

| Аргументы | Назначение и применение |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event — объект события; base — его цикл, fd — сокет/сигнал, events — условия активации. Callback/cb получает событие с arg; finalize cb вызывается после завершения его обслуживания. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active передаёт callback маску res; ncalls не используется. Add/once/loopexit читает timeout/tv, pending записывает срок в tv. Flags задаёт режим loop/finalize. Npriorities задаёт число приоритетов, pri — приоритет события. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment возвращает параметры события через эти выходные указатели. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg хранит настройки цикла. Method исключает backend, feature требует возможности, flag включает режим, cpus задаёт подсказку числа CPU. Max_interval/max_callbacks ограничивает пакет обработки для приоритетов начиная с min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which выбирает категории debug logging; callbacks malloc_fn/realloc_fn/free_fn задают управление памятью libevent. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L14367)

  Сделайте событие активным.

  **Форма вызова [`event_active`](../../docs/core_catalog/bindings/net.lm2#L14367):**

  ```lm2
  net\event\libevent\active(input_ev input_res input_ncalls)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать эту function для ожидающего или не ожидающего события, чтобы сделать его активным, чтобы его callback выполнялся с помощью event_base_dispatch() или event_base_loop().

  Одним из распространенных способов использования в многопоточных программах является пробуждение thread, выполняющего event_base_loop(), из другого thread.

  </details>

  **Реализация C:** [event.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2915)

  Источник: [event.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1276) · [Адаптер LMX: net.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14358) · [event.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1291) · [Адаптер LMX: net.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14358)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_aa37703d68629e10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L14381)

  Добавьте событие в набор ожидающих событий.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_add`](../../docs/core_catalog/bindings/net.lm2#L14381):**

  ```lm2
  net\event\libevent\add(input_ev input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_add() планирует выполнение события 'ev', когда происходит условие, указанное event_assign() или event_new(), или когда время, указанное в timeout, истекло.  Если timeout равен NULL, timeout не возникает, и function будет вызываться только в случае возникновения соответствующего события.  Событие в argument ev должно быть уже инициализировано function event_assign() или event_new() и не может использоваться в вызовах event_assign() до тех пор, пока оно не перестанет быть ожидающим.

  Если событие в argument ev уже имеет запланированный timeout, вызов event_add() заменяет старый timeout новым, если tv не NULL.

  см.: event_del(), event_assign(), event_new()

  </details>

  **Реализация C:** [event.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2498)

  Источник: [event.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1211) · [Адаптер LMX: net.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14372) · [event.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1233) · [Адаптер LMX: net.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14372)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2778bef8bf38c4f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L14403)

  Подготовьте новую, уже выделенную structure событий для добавления.

  **Результат:** 0 в случае успеха или -1 в случае недопустимых argument.

  **Форма вызова [`event_assign`](../../docs/core_catalog/bindings/net.lm2#L14403):**

  ```lm2
  net\event\libevent\assign(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_assign() подготавливает structure событий ev для использования в будущих вызовах event_add() и event_del().  В отличие от event_new(), он сам не выделяет memory: для этого требуется, чтобы вы уже выделили событие structure, возможно, в heap.  Обычно это приводит к тому, что ваш код будет зависеть от размера structure событий и тем самым создаст несовместимость с будущими версиями Libevent.

  Самый простой способ избежать этой проблемы — просто использовать event_new() и
  Вместо этого event_free().

  Немного более сложный способ обеспечить готовность вашего кода к будущему — использовать event_get_struct_event_size() для определения необходимого размера события во время выполнения.

  Обратите внимание, что вызывать эту function для активного или ожидающего события небезопасно.  При этом WILL повреждает внутренние structure данных в Libevent и приводит к странным, трудно диагностируемым ошибкам.  Вы _can_ используете event_assign для изменения существующего события, но только если оно не активно или не ожидает!

  argument этой function и поведение создаваемых ею событий такие же, как для event_new().

  см.: event_new(), event_add(), event_del(), event_base_once(),
  event_get_struct_event_size()

  </details>

  **Реализация C:** [event.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2127)

  Источник: [event.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1093) · [Адаптер LMX: net.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14386) · [event.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1132) · [Адаптер LMX: net.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14386)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_51b37fa35eef5070).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14254)

  Вводит method события, которого следует избегать в конфигурации.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14254):**

  ```lm2
  net\event\libevent\config_avoid_method(input_cfg input_method)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать, чтобы избежать механизмов событий, которые не поддерживают определенные type file descriptor, или для отладки, чтобы избежать определенных механизмов событий.  Приложение может использовать несколько баз событий для размещения несовместимых type file descriptor.

  </details>

  **Реализация C:** [event.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1181)

  Источник: [event.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-477) · [Адаптер LMX: net.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14245) · [event.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14245)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eb8d012952d41e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L16599)

  Освобождает всю memory, связанную с object конфигурации события.

  **Форма вызова [`event_config_free`](../../docs/core_catalog/bindings/net.lm2#L16599):**

  ```lm2
  net\event\libevent\config_free(input_cfg)
  ```

  **Реализация C:** [event.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1160)

  Источник: [event.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-469) · [Адаптер LMX: net.lm2:16594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16594) · [event.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:16594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16594)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ac141703798839e9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L15568)

  Выделяет новый object конфигурации событий.

  **Результат:** object event_config, который можно использовать для хранения конфигурации, или NULL, если возникла ошибка.

  **Форма вызова [`event_config_new`](../../docs/core_catalog/bindings/net.lm2#L15568):**

  ```lm2
  net\event\libevent\config_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object конфигурации событий можно использовать для изменения поведения базы событий.

  см.: event_base_new_with_config(), event_config_free(), event_config

  </details>

  **Реализация C:** [event.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1136)

  Источник: [event.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-456) · [Адаптер LMX: net.lm2:15561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15561) · [event.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-467) · [Адаптер LMX: net.lm2:15561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15561)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_112cf53faa61fce1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L14283)

  Вводит обязательную функцию method события, необходимую приложению.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_config_require_features`](../../docs/core_catalog/bindings/net.lm2#L14283):**

  ```lm2
  net\event\libevent\config_require_features(input_cfg input_feature)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что не каждая функция или комбинация функций поддерживается на каждой платформе.  Код, запрашивающий функции, должен быть подготовлен к обработке случая, когда event_base_new_with_config() возвращает NULL, например:

  event_config_require_features(cfg, EV_FEATURE_ET); база = event_base_new_with_config(cfg); if (base == NULL) { Здесь мы не можем получить поведение, запускаемое по краю.
  event_config_require_features(cfg, 0); база = event_base_new_with_config(cfg); }

  см.: event_method_feature, event_base_new_with_config()

  </details>

  **Реализация C:** [event.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1198)

  Источник: [event.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14273) · [event.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:14273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14273)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5e070aac9bcbdc0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L14297)

  Устанавливает один или несколько flag для настройки того, какие части конечного event_base будут инициализированы и как они будут работать.

  **Форма вызова [`event_config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L14297):**

  ```lm2
  net\event\libevent\config_set_flag(input_cfg input_flag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: event_base_config_flags, event_base_new_with_config()

  </details>

  **Реализация C:** [event.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1172)

  Источник: [event.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-611) · [Адаптер LMX: net.lm2:14287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14287) · [event.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-618) · [Адаптер LMX: net.lm2:14287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14287)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0caeb88ecdeb45ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L14321)

  Запишите интервал и/или количество callback, после которых база событий должна проверить наличие новых событий. По умолчанию база событий будет запускать столько событий, сколько активировано с наивысшим активированным приоритетом, прежде чем проверять наличие новых событий. Если вы настроите его, установив max_interval, он будет проверять время после каждого callback и не позволит пройти более max_interval перед проверкой новых событий. Если вы настроите его, установив для max_callbacks значение >= 0, перед проверкой новых событий он будет выполнять не более callback max_callbacks.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L14321):**

  ```lm2
  net\event\libevent\config_set_max_dispatch_interval(input_cfg input_max_interval input_max_callbacks input_min_priority)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта опция может уменьшить задержку событий с высоким приоритетом и избежать инверсии приоритетов, когда несколько событий с низким приоритетом не позволяют нам опросить события с высоким приоритетом, но за счет небольшого снижения пропускной способности.  Используйте его с осторожностью!

  </details>

  **Реализация C:** [event.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1217)

  Источник: [event.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-632) · [Адаптер LMX: net.lm2:14302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14302) · [event.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-661) · [Адаптер LMX: net.lm2:14302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14302)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f9bfeda706c15992).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L14269)

  Записывает подсказку о количестве процессоров в системе. Это используется для настройки thread pool и т. д. для достижения оптимальной производительности. В Libevent 2.0 он есть только в Windows и только тогда, когда используется IOCP.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L14269):**

  ```lm2
  net\event\libevent\config_set_num_cpus_hint(input_cfg input_cpus)
  ```

  **Реализация C:** [event.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1208)

  Источник: [event.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14259) · [event.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-630) · [Адаптер LMX: net.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14259)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_04f0409438304710).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L16434)

  Когда режим отладки включен, сообщает Libevent, что событие больше не следует считать назначенным. Когда режим отладки не включен, ничего не делает.

  **Форма вызова [`event_debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L16434):**

  ```lm2
  net\event\libevent\debug_unassign(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать только в случае недобавленного события.

  см.: event_enable_debug_mode()

  </details>

  **Реализация C:** [event.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2251)

  Источник: [event.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16428) · [event.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16428)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_119b9432b55ba9d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L16424)

  Удалить событие из набора отслеживаемых событий.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_del`](../../docs/core_catalog/bindings/net.lm2#L16424):**

  ```lm2
  net\event\libevent\del(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_del() отменит событие в argument ev.  Если событие уже выполнено или никогда не добавлялось, вызов не будет иметь никакого эффекта.

  см.: event_add()

  </details>

  **Реализация C:** [event.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2801)

  Источник: [event.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1247) · [Адаптер LMX: net.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16417) · [event.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1259) · [Адаптер LMX: net.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16417)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ed45d876d0d16da8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L16451)

  Аналогично event_del(), но всегда блокируется, пока callback события выполняется в другом thread, даже если событие было создано с flag EV_FINALIZE.

  **Форма вызова [`event_del_block`](../../docs/core_catalog/bindings/net.lm2#L16451):**

  ```lm2
  net\event\libevent\del_block(input_ev)
  ```

  **Реализация C:** [event.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2807)

  Источник: [event.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1268) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444) · [event.h:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1274) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_18d4867401e46262).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L16458)

  Как event_del(), но никогда не блокируется, пока callback события выполняется в другом thread, даже если событие было создано без flag EV_FINALIZE.

  **Форма вызова [`event_del_noblock`](../../docs/core_catalog/bindings/net.lm2#L16458):**

  ```lm2
  net\event\libevent\del_noblock(input_ev)
  ```

  **Реализация C:** [event.c:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2813)

  Источник: [event.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1261) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444) · [event.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1267) · [Адаптер LMX: net.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16444)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bdf387f0cc5f561c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L15452)

  Цикл обработки событий.

  **Форма вызова [`event_dispatch`](../../docs/core_catalog/bindings/net.lm2#L15452):**

  ```lm2
  net\event\libevent\dispatch()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подобен event_base_dispatch(), но использует базу "current".

  Постоянно ждите событий.  Выходим, только если не осталось событий.

  устарела: эта function признана устаревшей, поскольку ее легко сбить с толку многократными вызовами event_init(), а также потому, что она небезопасна для многопоточного использования.  Замена — event_base_dispatch().

  см.: event_base_dispatch(), event_init()

  </details>

  **Реализация C:** [event.c:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1823)

  Источник: [event.c:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1818) · [event_compat.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_714cab424469dae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L10597)

  Включите журналы отладки и отправьте их обработчику журналов по умолчанию.

  **Форма вызова [`event_enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L10597):**

  ```lm2
  net\event\libevent\enable_debug_logging(input_which)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это глобальная настройка; если вы собираетесь его вызывать, вы должны вызывать его перед любыми вызовами, создающими базу событий.  Вы должны вызвать его перед любым многопоточным использованием Libevent.

  Журналы отладки содержат много информации.

  </details>

  **Реализация C:** [log.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-76)

  Источник: [event.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-760) · [Адаптер LMX: net.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10590) · [event.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-775) · [Адаптер LMX: net.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10590)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_efc3bbd289e3c4ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15607)

  Включите в Libevent некоторые относительно дорогостоящие проверки отладки, которые обычно отключаются. Как правило, эти проверки приводят к тому, что код, который в противном случае загадочным образом вышел бы из строя, раньше терпит неудачу с ошибкой утверждения. Обратите внимание, что этот method необходимо вызывать до создания каких-либо событий или event_bases.

  **Форма вызова [`event_enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15607):**

  ```lm2
  net\event\libevent\enable_debug_mode()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В настоящее время режим отладки может обнаружить следующие ошибки:
  Событие переназначается при его добавлении. Любая function вызывается по неназначенному событию.

  Обратите внимание, что режим отладки использует memory для отслеживания каждого события, которое было инициализировано (через event_assign, event_set,  или event_new), но еще не выпущено (через event_free или event_debug_unassign).  Если вы хотите использовать режим отладки и у вас заканчивается memory, вам нужно будет использовать event_debug_unassign, чтобы явно прекратить отслеживание событий, которые больше не считаются настройкой.

  см.: event_debug_unassign()

  </details>

  **Реализация C:** [event.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-570)

  Источник: [event.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600) · [event.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-322) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e9b803f2008e5ae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L15399)

  **Форма вызова [`event_finalize`](../../docs/core_catalog/bindings/net.lm2#L15399):**

  ```lm2
  net\event\libevent\finalize(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [event.c:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2291)

  Источник: [event.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1179) · [Адаптер LMX: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15390) · [event.c:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2291)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1f6439cc0eccf628).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L16440)

  Освободить событие структуры, * возвращенное функцией event_new().

  **Форма вызова [`event_free`](../../docs/core_catalog/bindings/net.lm2#L16440):**

  ```lm2
  net\event\libevent\free(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если событие является ожидающим или активным, эта function сначала делает его не ожидающим и неактивным.

  </details>

  **Реализация C:** [event.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2237)

  Источник: [event.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1134) · [Адаптер LMX: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16428) · [event.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1141) · [Адаптер LMX: net.lm2:16428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16428)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bc8d1f5cbcad48ff).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L15406)

  **Форма вызова [`event_free_finalize`](../../docs/core_catalog/bindings/net.lm2#L15406):**

  ```lm2
  net\event\libevent\free_finalize(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [event.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2297)

  Источник: [event.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1181) · [Адаптер LMX: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15390) · [event.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2297)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_746a868276127e3e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L12014)

  Извлеките _all_ argument, данных для создания данного события. event_base копируется в *base_out, fd копируется в *fd_out и так далее.

  **Форма вызова [`event_get_assignment`](../../docs/core_catalog/bindings/net.lm2#L12014):**

  ```lm2
  net\event\libevent\get_assignment(input_event input_base_out input_fd_out input_events_out input_callback_out input_arg_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если какой-либо из argument "_out" равен NULL, он будет проигнорирован.

  </details>

  **Реализация C:** [event.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2433)

  Источник: [event.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1379) · [Адаптер LMX: net.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11998) · [event.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1387) · [Адаптер LMX: net.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11998)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b312bc72d410bb17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L15759)

  Получите event_base, связанный с событием.

  **Форма вызова [`event_get_base`](../../docs/core_catalog/bindings/net.lm2#L15759):**

  ```lm2
  net\event\libevent\get_base(input_ev)
  ```

  **Реализация C:** [event.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2463)

  Источник: [event.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1348) · [Адаптер LMX: net.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15753) · [event.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1352) · [Адаптер LMX: net.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15753)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_876d5ec66524be9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L15712)

  Верните callback, назначенный событию.

  **Форма вызова [`event_get_callback`](../../docs/core_catalog/bindings/net.lm2#L15712):**

  ```lm2
  net\event\libevent\get_callback(input_ev)
  ```

  **Реализация C:** [event.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2477)

  Источник: [event.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1360) · [Адаптер LMX: net.lm2:15706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15706) · [event.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1364) · [Адаптер LMX: net.lm2:15706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15706)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2754c559ffe777be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L15749)

  Верните argument callback, назначенный событию.

  **Форма вызова [`event_get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L15749):**

  ```lm2
  net\event\libevent\get_callback_arg(input_ev)
  ```

  **Реализация C:** [event.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2484)

  Источник: [event.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1366) · [Адаптер LMX: net.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15743) · [event.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1370) · [Адаптер LMX: net.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15743)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_af6efc3fea85cb56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L15769)

  Возвращает события (EV_READ, EV_WRITE, etc), назначенные событию.

  **Форма вызова [`event_get_events`](../../docs/core_catalog/bindings/net.lm2#L15769):**

  ```lm2
  net\event\libevent\get_events(input_ev)
  ```

  **Реализация C:** [event.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2470)

  Источник: [event.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1354) · [Адаптер LMX: net.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15763) · [event.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1358) · [Адаптер LMX: net.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15763)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_04636c34fce4a57e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L15722)

  Получите socket или сигнал, назначенный событию, или -1, если у события нет socket.

  **Форма вызова [`event_get_fd`](../../docs/core_catalog/bindings/net.lm2#L15722):**

  ```lm2
  net\event\libevent\get_fd(input_ev)
  ```

  **Реализация C:** [event.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2456)

  Источник: [event.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1341) · [Адаптер LMX: net.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15716) · [event.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1346) · [Адаптер LMX: net.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15716)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_02b8e224202ffb03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L15416)

  Получите механизм уведомления о событиях ядра, используемый Libevent.

  **Форма вызова [`event_get_method`](../../docs/core_catalog/bindings/net.lm2#L15416):**

  ```lm2
  net\event\libevent\get_method()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe интерфейс не требуется — информация должна быть одинаковой для всех thread.

  устарела: эта function устарела и заменена на event_base_get_method(). Его использование устарело, поскольку оно основано на базе "current", настроенной с помощью event_init().

  см.: event_base_get_method()

  </details>

  **Реализация C:** [event.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3487)

  Источник: [event.c:3481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3481) · [event_compat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-151) · [Адаптер LMX: net.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15410)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8de02d7f0609a3eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L15732)

  Возвращает приоритет события.

  **Форма вызова [`event_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15732):**

  ```lm2
  net\event\libevent\get_priority(input_ev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: event_priority_init(), event_get_priority()

  </details>

  **Реализация C:** [event.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2491)

  Источник: [event.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1372) · [Адаптер LMX: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15726) · [event.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1377) · [Адаптер LMX: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15726)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eedf035434ef784a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15597)

  Возвращает размер события структуры, с которым была скомпилирована библиотека Libevent.

  **Форма вызова [`event_get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15597):**

  ```lm2
  net\event\libevent\get_struct_event_size()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет не GREATER, а sizeof(struct event), если вы используете ту же версию Libevent, с которой было создано ваше приложение, но в противном случае это может быть не так.

  Обратите внимание, что это может быть SMALLER, а не sizeof(struct event), если какая-то будущая версия Libevent добавит дополнительное дополнение в конец события структуры.
  Мы могли бы сделать это, чтобы обеспечить совместимость ABI между различными версиями Libevent.

  </details>

  **Реализация C:** [event.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2450)

  Источник: [event.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1391) · [Адаптер LMX: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15591) · [event.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1405) · [Адаптер LMX: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15591)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ccce22e58de3d749).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L15434)

  Получает все механизмы уведомления о событиях, поддерживаемые Libevent.

  **Результат:** array с pointer на имена method поддержки.
  Конец array обозначается pointer NULL.  При возникновении ошибки возвращается NULL.

  **Форма вызова [`event_get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L15434):**

  ```lm2
  net\event\libevent\get_supported_methods()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает механизм событий в порядке, предпочитаемом Libevent.  Обратите внимание, что этот список будет включать все серверные части, для которых Libevent скомпилировал поддержку, и не обязательно проверять ваш OS, чтобы узнать, имеет ли он необходимые ресурсы.

  </details>

  **Реализация C:** [event.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1104)

  Источник: [event.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-384) · [Адаптер LMX: net.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15426) · [event.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-397) · [Адаптер LMX: net.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15426)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_565dea319d22dc70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L15423)

  Получите версию Libevent.

  **Результат:** string, содержащая номер версии Libevent

  **Форма вызова [`event_get_version`](../../docs/core_catalog/bindings/net.lm2#L15423):**

  ```lm2
  net\event\libevent\get_version()
  ```

  <a id="worked-capi_282483f696452efa"></a>
  **Пример на LMX · `event_get_version`**

  Сохраним адрес, возвращённый `get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\event\libevent\get_version()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это даст вам версию библиотеки, с которой вы в данный момент связаны, а не версию заголовков, с которыми вы скомпилировали.

  function для отладки

  </details>

  **Реализация C:** [event.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3470)

  Источник: [event.c:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3467) · [event.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1407) · [Адаптер LMX: net.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15410)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_282483f696452efa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L15443)

  Возвращает числовое представление версии Либевента.

  **Форма вызова [`event_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L15443):**

  ```lm2
  net\event\libevent\get_version_number()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это даст вам версию библиотеки, с которой вы сейчас связаны, а не версию заголовков, которые вы использовали для компиляции.

  В этом format используется по одному byte для основной, дополнительной и исправленной частей номера версии.  Младший byte не используется.  Например, версия 2.0.1-alpha имеет числовое представление 0x02000100.

  </details>

  **Реализация C:** [event.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3476)

  Источник: [event.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1419) · [Адаптер LMX: net.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15437) · [event.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15437)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b2418429c3610cc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L15558)

  Инициализируйте событие API.

  **Форма вызова [`event_init`](../../docs/core_catalog/bindings/net.lm2#L15558):**

  ```lm2
  net\event\libevent\init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Событие API необходимо инициализировать с помощью event_init(), прежде чем его можно будет использовать.  Устанавливает глобальную текущую базу, которая используется для событий, с которыми не связана никакая база.

  устарела: эта function устарела, поскольку она заменяет "current"
  event_base,  и совершенно небезопасна для многопоточного использования.  Замена — event_base_new().

  см.: event_base_set(), event_base_new()

  </details>

  **Реализация C:** [event.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-505)

  Источник: [event_compat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15545) · [event_compat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15545)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_69f3cf2b2df44ac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L15739)

  Проверьте, может ли быть инициализирована structure событий.

  **Результат:** 1, если structure может быть инициализирована, или 0, если она не была инициализирована.

  **Форма вызова [`event_initialized`](../../docs/core_catalog/bindings/net.lm2#L15739):**

  ```lm2
  net\event\libevent\initialized(input_ev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_initialized() можно использовать для проверки инициализации события.

  Предупреждение: эта function полезна только для того, чтобы отличить обнуленный участок memory от инициализированного события, ее легко можно спутать с неинициализированной memory.  Таким образом, его следует использовать только для того, чтобы отличить инициализированное событие от нуля.

  </details>

  **Реализация C:** [event.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2424)

  Источник: [event.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1318) · [Адаптер LMX: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15726) · [event.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1334) · [Адаптер LMX: net.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15726)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ac9ba8148ed8528).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L11422)

  Обрабатывать события.

  **Форма вызова [`event_loop`](../../docs/core_catalog/bindings/net.lm2#L11422):**

  ```lm2
  net\event\libevent\loop(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ведет себя как event_base_loop(), но использует базу "current".

  не thread-safe

  устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loop().

  см.: event_base_loop(), event_init()

  </details>

  **Реализация C:** [event.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1931)

  Источник: [event.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1928) · [event_compat.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11416)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b78a67b32c0d5076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15513)

  Немедленно прервите активную функцию event_loop().

  **Форма вызова [`event_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15513):**

  ```lm2
  net\event\libevent\loopbreak()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ведет себя как event_base_loopbreakt(), за исключением того, что она использует базу "current".

  устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loopbreak().

  см.: event_base_loopbreak(), event_init()

  </details>

  **Реализация C:** [event.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1865)

  Источник: [event_compat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446) · [event_compat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c53d66998a1b17a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L15943)

  Выйдите из event loop по истечении указанного времени.

  **Форма вызова [`event_loopexit`](../../docs/core_catalog/bindings/net.lm2#L15943):**

  ```lm2
  net\event\libevent\loopexit(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ведет себя как event_base_loopexit(), за исключением того, что она использует базу "current".

  устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loopexit().

  см.: event_init, event_base_loopexit()

  </details>

  **Реализация C:** [event.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1851)

  Источник: [event_compat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15936) · [event_compat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15936)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3431ed0ada413295).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L13971)

  Выделите и назначьте новую structure событий, готовую к добавлению.

  **Результат:** вновь выделенное событие структуры, которое позже должно быть освобождено с помощью event_free() или NULL, если произошла ошибка.

  **Форма вызова [`event_new`](../../docs/core_catalog/bindings/net.lm2#L13971):**

  ```lm2
  net\event\libevent\new(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_new() возвращает новое событие, которое можно использовать в будущих вызовах event_add() и event_del().  argument fd и event определяют, какие условия вызовут событие; argument callback и callback_arg сообщают Libevent, что делать, когда событие становится активным.

  Если события содержат один из EV_READ, EV_WRITE,  или EV_READ|EV_WRITE, , то fd — это file descriptor или socket, который должен отслеживаться на предмет готовности к чтению, готовности к записи или готовности к любой операции (соответственно).  Если события содержат EV_SIGNAL, то fd — это номер сигнала, которого следует ожидать.  Если события не содержат ни одного из этих flag, то событие может быть вызвано только timeout или ручной активацией с помощью event_active(): В этом случае fd должен быть -1.

  flag EV_PERSIST также можно передать в argument событий: он делает event_add() постоянным до тех пор, пока не будет вызван event_del().

  flag EV_ET совместим с EV_READ и EV_WRITE и поддерживается только некоторыми серверными модулями.  Он сообщает Libevent использовать события, запускаемые по фронту.

  flag EV_TIMEOUT здесь не действует.

  Это нормально, когда несколько событий прослушивают один и тот же fds; но они либо все должны запускаться по фронту, либо не все должны запускаться по фронту.

  Когда событие станет активным, event loop запустит предоставленную callback с тремя argument.  Первым будет предоставленное значение fd.  Второе будет битовым полем событий, которые сработали:
  EV_READ, EV_WRITE,  или EV_SIGNAL.  Здесь flag EV_TIMEOUT указывает на то, что произошел timeout, а EV_ET указывает на то, что произошло событие, инициированное фронтом.  Третьим событием будет предоставленный вами pointer callback_arg.

  см.: event_free(), event_add(), event_del(), event_assign()

  </details>

  **Реализация C:** [event.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2222)

  Источник: [event.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1041) · [Адаптер LMX: net.lm2:13956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13956) · [event.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1090) · [Адаптер LMX: net.lm2:13956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13956)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_accc9cbe27e2fbae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L11767)

  Запланируйте одноразовое событие.

  **Форма вызова [`event_once`](../../docs/core_catalog/bindings/net.lm2#L11767):**

  ```lm2
  net\event\libevent\once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  не потокобезопасен, событие запланировано один раз.

  устарела: эта function устарела и заменена на event_base_once(). Его использование устарело, поскольку оно основано на базе "current", настроенной с помощью event_init().

  см.: event_base_once()

  </details>

  **Реализация C:** [event.c:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2056)

  Источник: [event.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2054) · [event_compat.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:11753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11753)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f3a71d0a07fff951).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L12032)

  Проверяет, ожидается ли определенное событие или запланировано.

  **Результат:** true, если событие ожидает какого-либо события в 'what' (то есть оно было добавлено) или 0, если событие не добавлено.

  **Форма вызова [`event_pending`](../../docs/core_catalog/bindings/net.lm2#L12032):**

  ```lm2
  net\event\libevent\pending(input_ev input_events input_tv)
  ```

  **Реализация C:** [event.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2389)

  Источник: [event.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1293) · [Адаптер LMX: net.lm2:12019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12019) · [event.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1307) · [Адаптер LMX: net.lm2:12019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12019)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3d029b55a8ce4e45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L11428)

  Установите количество различных приоритетов событий.

  **Форма вызова [`event_priority_init`](../../docs/core_catalog/bindings/net.lm2#L11428):**

  ```lm2
  net\event\libevent\priority_init(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function признана устаревшей, поскольку ее легко сбить с толку многократными вызовами event_init(), а также потому, что она небезопасна для многопоточного использования.  Замена — event_base_priority_init().

  см.: event_base_priority_init()

  </details>

  **Реализация C:** [event.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1234)

  Источник: [event_compat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11416) · [event_compat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:11416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11416)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_fce1877ea7d570ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L14353)

  Назначьте приоритет событию.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_priority_set`](../../docs/core_catalog/bindings/net.lm2#L14353):**

  ```lm2
  net\event\libevent\priority_set(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите приоритет события. Если событие уже запланировано, изменить приоритет не получится.

  см.: event_priority_init(), event_get_priority()

  </details>

  **Реализация C:** [event.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2370)

  Источник: [event.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2364) · [event.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1481) · [Адаптер LMX: net.lm2:14344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14344)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4a6eecfbab6efc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L16545)

  Повторная инициализация базы событий после разветвления

  **Результат:** 0 в случае успеха или -1, если некоторые события не удалось добавить повторно.

  **Форма вызова [`event_reinit`](../../docs/core_catalog/bindings/net.lm2#L16545):**

  ```lm2
  net\event\libevent\reinit(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Некоторые механизмы событий не сохраняются после разветвления.   Базу событий необходимо повторно инициализировать с помощью function event_reinit().

  повторно инициализировать базу событий после разветвления

  см.: event_base_new()

  </details>

  **Реализация C:** [event.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-981)

  Источник: [event.c:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-979) · [event.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-346) · [Адаптер LMX: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16524)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_98430fd82ca93f36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L15523)

  Возвращает значение, используемое для указания того, что само событие должно использоваться в качестве argument callback.

  **Результат:** значение, которое будет передано в качестве argument callback в event_new() или event_assign().

  **Форма вызова [`event_self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L15523):**

  ```lm2
  net\event\libevent\self_cbarg()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_new() принимает argument callback, который передается callback события. Чтобы указать, что argument, передаваемый в callback, является событием, которое возвращает event_new(), передайте return value event_self_cbarg() в качестве argument callback для event_new().

  Например:

  struct event *ev = event_new(base, sock,events,callback,%event_self_cbarg());

  Для совместимости с event_new() можно передать return value этой function в качестве argument callback для event_assign() — это дает тот же результат, что и прямая передача события.

  см.: event_new(), event_assign()

  </details>

  **Реализация C:** [event.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2202)

  Источник: [event.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1016) · [Адаптер LMX: net.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15516) · [event.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1039) · [Адаптер LMX: net.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15516)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0c0a9029fd0d6ad0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L14339)

  Подготовьте structure события для добавления.

  **Форма вызова [`event_set`](../../docs/core_catalog/bindings/net.lm2#L14339):**

  ```lm2
  net\event\libevent\set(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: event_set() не рекомендуется для нового кода, поскольку в большинстве случаев для безопасности требуется последующий вызов event_base_set().
  Вместо этого используйте event_assign() или event_new().

  </details>

  **Реализация C:** [event.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2193)

  Источник: [event_compat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-176) · [Адаптер LMX: net.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14326) · [event_compat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=ru#line-184) · [Адаптер LMX: net.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14326)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f3df4d48eb089c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L10846)

  Переопределить поведение Libevent в случае фатальной внутренней ошибки.

  **Форма вызова [`event_set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L10846):**

  ```lm2
  net\event\libevent\set_fatal_callback(input_cb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию Libevent вызовет выход (1), если ошибка программирования делает невозможным продолжение правильной работы.  Эта function позволяет вместо этого предоставить другой callback.  Обратите внимание: если function когда-либо вызывается, это означает, что что-то не так с вашей программой или с Libevent: любые последующие вызовы Libevent могут привести к неопределенному поведению.

  Libevent (почти) всегда регистрирует сообщение EVENT_LOG_ERR перед вызовом этой function; посмотрите последнее сообщение журнала, чтобы узнать, почему Libevent умер.

  </details>

  **Реализация C:** [log.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-84)

  Источник: [event.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-742) · [Адаптер LMX: net.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10841) · [event.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-755) · [Адаптер LMX: net.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10841)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_13e00eb557254393).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L10882)

  Перенаправить сообщения журнала Libevent.

  **Форма вызова [`event_set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L10882):**

  ```lm2
  net\event\libevent\set_log_callback(input_cb)
  ```

  **Реализация C:** [log.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-213)

  Источник: [event.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-722) · [Адаптер LMX: net.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10875) · [event.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-733) · [Адаптер LMX: net.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5140adb135a0dd90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L11696)

  Переопределить function, которые Libevent использует для управления memory.

  **Форма вызова [`event_set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L11696):**

  ```lm2
  net\event\libevent\set_mem_functions(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно для выделения memory Libevent использует стандартные function libc malloc, realloc и free.  Передача замен этих function в event_set_mem_functions() отменяет это поведение.

  Обратите внимание, что вся memory, возвращаемая из Libevent, будет выделена function замены, а не malloc() и realloc().  Таким образом, если вы заменили эти function, они не будут соответствовать memory free(), которую вы получаете от Libevent.  Вместо этого вы должны использовать предоставленную вами замену free_fn.

  Также обратите внимание, что если вы собираетесь вызвать эту function, вам следует сделать это перед любым вызовом любой function Libevent, выполняющей распределение.
  В противном случае эти function выделят свою memory с помощью malloc(), а затем освободит ее с помощью предоставленного вами free_fn.

  </details>

  **Реализация C:** [event.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3585)

  Источник: [event.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1516) · [Адаптер LMX: net.lm2:11687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11687) · [event.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1539) · [Адаптер LMX: net.lm2:11687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11687)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3581fd1e57f8cde2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15639)

  Освободите все глобально распределенные ресурсы, выделенные Libevent.

  **Форма вызова [`libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15639):**

  ```lm2
  net\event\libevent\libevent_global_shutdown()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не освобождает ресурсы, контролируемые разработчиком, такие как event_bases, события, буферные события, прослушиватели и т. д.  Он освобождает только такие ресурсы, как глобальные lock, которые невозможно освободить другим способом.

  На самом деле нет необходимости вызывать эту function перед выходом: каждый ресурс, который она освобождает, в любом случае будет освобожден при выходе.  В основном он существует для того, чтобы инструменты отладки утечки ресурсов не видели, что Libevent удерживает ресурсы на выходе.

  Эту function следует вызывать только в том случае, если другие function Libevent вызываться не будут, например, при правильном выходе из программы.

  </details>

  **Реализация C:** [event.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3946)

  Источник: [event.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600) · [event.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1666) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_713545821f884f86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### База и цикл событий

База удерживает регистрации и запускает обработку готовых событий.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb — цикл событий; cfg задаёт настройки нового цикла. Set связывает ev с base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events выбирает событие готовности, callback получает его с arg. Foreach_event вызывает fn для зарегистрированных событий с тем же arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags выбирает режим loop; tv задаёт задержку once/loopexit либо получает cached time. Npriorities задаёт число приоритетов. Type выбирает считаемые события, clear сбрасывает максимум; output — поток отчёта dump_events. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L13929)

  Активирует все ожидающие события для данного fd и mask событий.

  **Форма вызова [`event_base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L13929):**

  ```lm2
  net\event\libevent\base_active_by_fd(input_base input_fd input_events)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function активирует только ожидающие события.  События, которые не были добавлены, не станут активными.

  </details>

  **Реализация C:** [event.c:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3840)

  Источник: [event.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1562) · [Адаптер LMX: net.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13920) · [event.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1573) · [Адаптер LMX: net.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13920)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cfa23c3fd857adaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L16477)

  Цикл диспетчеризации событий

  **Результат:** 0 в случае успеха, -1, если произошла ошибка, или 1, если мы вышли из-за отсутствия ожидающих или активных событий.

  **Форма вызова [`event_base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L16477):**

  ```lm2
  net\event\libevent\base_dispatch(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот цикл будет запускать базу событий до тех пор, пока не исчезнут ожидающие или активные события, или пока что-то не вызовет event_base_loopbreak() или event_base_loopexit().

  см.: event_base_loop()

  </details>

  **Реализация C:** [event.c:1829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1829)

  Источник: [event.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470) · [event.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_32409816402c5b1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L14046)

  Записывает удобочитаемое описание всех вставленных и/или активных событий в предоставленный stream stdio.

  **Форма вызова [`event_base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L14046):**

  ```lm2
  net\event\libevent\base_dump_events(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это предназначено для отладки; его format не может быть одинаковым в разных версиях libevent.

  </details>

  **Реализация C:** [event.c:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3828)

  Источник: [event.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1548) · [Адаптер LMX: net.lm2:14039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14039) · [event.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1559) · [Адаптер LMX: net.lm2:14039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14039)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c84316023cb6570f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L13857)

  Перебирайте все добавленные или активные события в event loop и вызывайте заданный callback для каждого из них.

  **Результат:** 0, если мы перебирали каждое событие, или значение, возвращаемое callback, если цикл завершился досрочно.

  **Форма вызова [`event_base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L13857):**

  ```lm2
  net\event\libevent\base_foreach_event(input_base input_fn input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback не должен вызывать какую-либо function, которая изменяет базу событий, изменяет какое-либо событие в базе событий или добавляет или удаляет какое-либо событие из базы событий.  Это не поддерживается и приведет к неопределенному поведению — вероятно, к сбоям.

  event_base_foreach_event() удерживает lock event_base() в течение всего времени его работы: медленные callback не рекомендуются.

  Обратите внимание, что Libevent добавляет некоторые собственные события, чтобы часть его функциональности работала.  Вы не должны предполагать, что единственные события, с которыми вы столкнетесь, будут теми, которые вы добавили сами.

  callback должна вернуть 0, чтобы продолжить итерацию, или какое-либо другое integer, чтобы остановить итерацию.

  </details>

  **Реализация C:** [event.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3813)

  Источник: [event.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1592) · [Адаптер LMX: net.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13845) · [event.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1618) · [Адаптер LMX: net.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13845)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_16e4f7480de8b912).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L16514)

  Освободите всю memory, связанную с event_base, и освободите базу.

  **Форма вызова [`event_base_free`](../../docs/core_catalog/bindings/net.lm2#L16514):**

  ```lm2
  net\event\libevent\base_free(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function не закроет файлы fds и не освободит memory, переданную event_new в качестве argument callback.

  Если есть какие-либо ожидающие callback финализатора, эта function вызовет их.

  </details>

  **Реализация C:** [event.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-955)

  Источник: [event.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-680) · [Адаптер LMX: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16509) · [event.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-692) · [Адаптер LMX: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16509)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4a48b24cff169686).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L16520)

  Как event_base_free, но не запускать финализаторы.

  **Форма вызова [`event_base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L16520):**

  ```lm2
  net\event\libevent\base_free_nofinalize(input_arg1)
  ```

  **Реализация C:** [event.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-949)

  Источник: [event.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-694) · [Адаптер LMX: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16509) · [event.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:16509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16509)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_09bd217470e59479).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L15792)

  Возвращает bitmask функций, реализованных базой событий. Это будет побитовое OR одного или нескольких значений event_method_feature.

  **Форма вызова [`event_base_get_features`](../../docs/core_catalog/bindings/net.lm2#L15792):**

  ```lm2
  net\event\libevent\base_get_features(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: event_method_feature

  </details>

  **Реализация C:** [event.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-564)

  Источник: [event.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:15785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15785) · [event.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-584) · [Адаптер LMX: net.lm2:15785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15785)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_92c9cde96a6fb1d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L14240)

  Получите максимальное количество событий в заданном event_base, как указано в flag.

  **Результат:** количество событий, указанное во flag

  **Форма вызова [`event_base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L14240):**

  ```lm2
  net\event\libevent\base_get_max_events(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [event.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1315)

  Источник: [event.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-443) · [Адаптер LMX: net.lm2:14229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14229) · [event.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:14229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14229)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2b7b0bbd45a3ad46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L15781)

  Получите механизм уведомления о событиях ядра, используемый Libevent.

  **Результат:** string, идентифицирующая механизм событий ядра (kqueue, epoll и т. д.).

  **Форма вызова [`event_base_get_method`](../../docs/core_catalog/bindings/net.lm2#L15781):**

  ```lm2
  net\event\libevent\base_get_method(input_arg1)
  ```

  **Реализация C:** [event.c:1835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1835)

  Источник: [event.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-375) · [Адаптер LMX: net.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15774) · [event.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15774)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_59469cea266f6a57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L16589)

  Получите количество различных приоритетов событий.

  **Результат:** Количество различных приоритетов событий

  **Форма вызова [`event_base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L16589):**

  ```lm2
  net\event\libevent\base_get_npriorities(input_eb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: event_base_priority_init()

  </details>

  **Реализация C:** [event.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1280)

  Источник: [event.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1471) · [Адаптер LMX: net.lm2:16582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16582) · [event.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1479) · [Адаптер LMX: net.lm2:16582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16582)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_908f177a39f2cda5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L14224)

  Получает количество событий в event_base, указанное в flag.

  **Результат:** количество событий, указанное во flag

  **Форма вызова [`event_base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L14224):**

  ```lm2
  net\event\libevent\base_get_num_events(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f39065169f2b00fa"></a>
  **Пример на LMX · `event_base_get_num_events`**

  Сравним результат `base_get_num_events` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := net\event\libevent\base_get_num_events(inputStructEventBase1 inputUint2)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поскольку в базу событий добавлены некоторые внутренние события для работы некоторых ее функций, EVENT_BASE_COUNT_ADDED может возвращать больше событий, чем количество событий, добавленных вами с помощью event_add().

  Если вы передадите EVENT_BASE_COUNT_ACTIVE и EVENT_BASE_COUNT_ADDED вместе, активное событие будет засчитано дважды. Однако в будущих версиях libevent это может измениться.  return value является показателем рабочей нагрузки, но пользователю не следует полагаться на точное значение, поскольку оно может измениться в будущем.

  </details>

  **Реализация C:** [event.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1294)

  Источник: [event.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-422) · [Адаптер LMX: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14215) · [event.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-441) · [Адаптер LMX: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14215)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f39065169f2b00fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L16555)

  Если вызывается из callback для события, возвращает это событие.

  **Форма вызова [`event_base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L16555):**

  ```lm2
  net\event\libevent\base_get_running_event(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поведение этой function не определено при вызове извне callback для события.

  </details>

  **Реализация C:** [event.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2208)

  Источник: [event.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1309) · [Адаптер LMX: net.lm2:16549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16549) · [event.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1316) · [Адаптер LMX: net.lm2:16549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16549)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6dda938c70b4c28b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L14210)

  Устанавливает 'tv' в текущее время (возвращенное функцией gettimeofday()), просматривая кэшированное значение в 'base', если это возможно, и вызывая gettimeofday() или clock_gettime() в зависимости от ситуации, если кэшированного времени нет.

  **Форма вызова [`event_base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L14210):**

  ```lm2
  net\event\libevent\base_gettimeofday_cached(input_base input_tv)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как правило, это значение будет кэшироваться только во время фактической обработки callback событий и может быть очень неточным, если выполнение callback занимает много времени.

  Возвращает 0 в случае успеха и отрицательное значение в случае неудачи.

  </details>

  **Реализация C:** [event.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-438)

  Источник: [event.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1621) · [Адаптер LMX: net.lm2:14201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14201) · [event.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1633) · [Адаптер LMX: net.lm2:14201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1076e3ce8a395c35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L16484)

  Проверяет, было ли указание event_base_loopbreak() немедленно прервать event loop.

  **Результат:** true, если event_base_loopbreak() был вызван в этой базе событий, или 0 в противном случае

  **Форма вызова [`event_base_got_break`](../../docs/core_catalog/bindings/net.lm2#L16484):**

  ```lm2
  net\event\libevent\base_got_break(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вернет true для event_base в каждой точке после вызова event_base_loopbreak(), пока не будет выполнен следующий вход в event loop.

  см.: event_base_loopbreak()
  см.: event_base_got_exit()

  </details>

  **Реализация C:** [event.c:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1909)

  Источник: [event.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-897) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470) · [event.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-910) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f4c02001c59e8b83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L16491)

  Проверяет, получил ли event loop команду event_base_loopexit() на выход.

  **Результат:** true, если event_base_loopexit() был вызван в этой базе событий, или 0 в противном случае

  **Форма вызова [`event_base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L16491):**

  ```lm2
  net\event\libevent\base_got_exit(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вернет true для event_base в каждой точке после вызова event_loopexit(), пока не будет выполнен следующий вход в event loop.

  см.: event_base_loopexit()
  см.: event_base_got_break()

  </details>

  **Реализация C:** [event.c:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1919)

  Источник: [event.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-882) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470) · [event.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_31fd4ec49747bbb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L13985)

  Подождите, пока события станут активными, и запустите их callback.

  **Результат:** 0 в случае успеха, -1, если произошла ошибка, или 1, если мы вышли из-за отсутствия ожидающих или активных событий.

  **Форма вызова [`event_base_loop`](../../docs/core_catalog/bindings/net.lm2#L13985):**

  ```lm2
  net\event\libevent\base_loop(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это более гибкая версия event_base_dispatch().

  По умолчанию этот цикл будет запускать базу событий до тех пор, пока не исчезнут ожидающие или активные события или пока что-то не вызовет event_base_loopbreak() или event_base_loopexit().  Вы можете переопределить это поведение с помощью argument 'flags'.

  см.: event_base_loopexit(), event_base_dispatch(), EVLOOP_ONCE,
  EVLOOP_NONBLOCK

  </details>

  **Реализация C:** [event.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1937)

  Источник: [event.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-807) · [Адаптер LMX: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13976) · [event.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-826) · [Адаптер LMX: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13976)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_078414b9fe964ae4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L16498)

  Немедленно прервите активную функцию event_base_loop().

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L16498):**

  ```lm2
  net\event\libevent\base_loopbreak(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  event_base_loop() прервет цикл после завершения следующего события; event_base_loopbreak() обычно вызывается из callback этого события.
  Это поведение аналогично оператору "break;".

  Последующие вызовы event_base_loop() будут выполняться нормально.

  см.: event_base_loopexit()

  </details>

  **Реализация C:** [event.c:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1871)

  Источник: [event.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-846) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470) · [event.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_484f1091a0b8b1ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L16505)

  Прикажите активному event_base_loop() немедленно выполнить поиск новых событий.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L16505):**

  ```lm2
  net\event\libevent\base_loopcontinue(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function заставляет активную в данный момент event_base_loop() запустить цикл заново (сканируя новые события) после завершения callback текущего события.  Если event loop не запущен, эта function не имеет никакого эффекта.

  event_base_loopbreak() обычно вызывается из callback этого события.
  Это поведение аналогично оператору "continue;".

  Последующие вызовы event loop будут выполняться нормально.

  см.: event_base_loopbreak()

  </details>

  **Реализация C:** [event.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1890)

  Источник: [event.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-862) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470) · [event.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-880) · [Адаптер LMX: net.lm2:16470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cfa33e90186fe5db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L14079)

  Выйти из event loop через указанное время

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L14079):**

  ```lm2
  net\event\libevent\base_loopexit(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующая итерация event_base_loop() после истечения заданного таймера завершится нормально (обработав все события в очереди), а затем завершится без повторной блокировки событий.

  Последующие вызовы event_base_loop() будут проходить нормально.

  см.: event_base_loopbreak()

  </details>

  **Реализация C:** [event.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1858)

  Источник: [event.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:14069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14069) · [event.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-844) · [Адаптер LMX: net.lm2:14069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14069)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6198be5e3c1b5d10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L15552)

  Создайте и верните новый event_base для использования с остальной частью Libevent.

  **Результат:** новый event_base в случае успеха или NULL в случае неудачи.

  **Форма вызова [`event_base_new`](../../docs/core_catalog/bindings/net.lm2#L15552):**

  ```lm2
  net\event\libevent\base_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: event_base_free(), event_base_new_with_config()

  </details>

  **Реализация C:** [event.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-520)

  Источник: [event.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15545) · [event.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:15545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15545)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_085861865ad929fa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L15806)

  Инициализируйте событие API.

  **Результат:** инициализированный event_base, который можно использовать для регистрации событий, или NULL, если с помощью запрошенного event_config невозможно создать базу событий.

  **Форма вызова [`event_base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L15806):**

  ```lm2
  net\event\libevent\base_new_with_config(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте event_base_new_with_config() для инициализации новой базы событий, принимая во внимание указанную конфигурацию.  В настоящее время object конфигурации можно использовать, чтобы избежать определенных механизмов уведомления о событиях.

  см.: event_base_new(), event_base_free(), event_init(), event_assign()

  </details>

  **Реализация C:** [event.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-605)

  Источник: [event.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-665) · [Адаптер LMX: net.lm2:15797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15797) · [event.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-678) · [Адаптер LMX: net.lm2:15797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15797)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ee64172afe9db741).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L13951)

  Запланируйте разовое мероприятие

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_base_once`](../../docs/core_catalog/bindings/net.lm2#L13951):**

  ```lm2
  net\event\libevent\base_once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function event_base_once() аналогична event_new().  Однако он планирует callback ровно один раз и не требует от вызывающей стороны подготовки structure событий.

  Обратите внимание, что в Libevent 2.0 и более ранних версиях, если событие никогда не запускается, внутренняя memory, используемая для его хранения, никогда не будет освобождена.  В Libevent 2.1 внутренняя memory будет освобождена с помощью event_base_free(), если событие никогда не инициируется.  Однако значение 'arg' не будет освобождено в любом случае — вам придется освободить его самостоятельно, если вы хотите, чтобы оно исчезло.

  </details>

  **Реализация C:** [event.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2065)

  Источник: [event.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1184) · [Адаптер LMX: net.lm2:13934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13934) · [event.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1209) · [Адаптер LMX: net.lm2:13934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13934)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cc31fc81ea9fdc12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L13993)

  Установите количество различных приоритетов событий

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`event_base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L13993):**

  ```lm2
  net\event\libevent\base_priority_init(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию Libevent планирует все активные события с одинаковым приоритетом.
  Однако некоторое время желательно обрабатывать некоторые события с более высоким приоритетом, чем другие.  По этой причине Libevent поддерживает queue со строгим приоритетом.  Активные события с более низким приоритетом всегда обрабатываются раньше событий с более высоким приоритетом.

  Количество различных приоритетов можно изначально установить с помощью function event_base_priority_init().  Эту function следует вызывать перед первым вызовом event_base_dispatch().  function event_priority_set() можно использовать для назначения приоритета событию.  По умолчанию Libevent назначает средний приоритет всем событиям, если их приоритет не установлен явно.

  Обратите внимание, что события со срочным приоритетом могут остановить события с менее срочным приоритетом: после выполнения всех callback с срочным приоритетом Libevent снова проверяет наличие более срочных событий, прежде чем запускать менее срочные события.  callback менее срочных событий не будут выполняться до тех пор, пока не останется более срочных событий, чем они, которые хотят быть активными.

  см.: event_priority_set()

  </details>

  **Реализация C:** [event.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1240)

  Источник: [event.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1441) · [Адаптер LMX: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13976) · [event.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1469) · [Адаптер LMX: net.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13976)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3477461d34689354).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L14184)

  Свяжите другую базу событий с событием.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_base_set`](../../docs/core_catalog/bindings/net.lm2#L14184):**

  ```lm2
  net\event\libevent\base_set(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Событие, которое необходимо связать, не должно быть в данный момент активным или ожидающим.

  </details>

  **Реализация C:** [event.c:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2178)

  Источник: [event.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-777) · [Адаптер LMX: net.lm2:14175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14175) · [event.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-787) · [Адаптер LMX: net.lm2:14175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14175)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_fcecdccc8b9e7b79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L16531)

  Обновите cached_tv в 'base' до текущего времени.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`event_base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L16531):**

  ```lm2
  net\event\libevent\base_update_cache_time(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для выборочного повышения точности значения кэшированного времени в 'base' во время callback, выполнение которых занимает много времени.

  Эта function не оказывает никакого эффекта, если база в данный момент не находится в event loop или если кэширование времени отключено с помощью EVENT_BASE_FLAG_NO_CACHE_TIME.

  </details>

  **Реализация C:** [event.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-475)

  Источник: [event.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1636) · [Адаптер LMX: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16524) · [event.h:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=ru#line-1649) · [Адаптер LMX: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16524)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3ab997edb248fb3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

| Аргументы | Назначение и применение |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal добавляет запись с tag в evbuf/buf. Unmarshal читает src/evbuf, проверяет need_tag либо возвращает ptag и переносит payload в dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal читает data/number/integer/string; unmarshal записывает data/pinteger/pstring. Len — число байтов. Plength получает длину записи либо payload для соответствующего запроса. |
| `base`, `cbs`, `id_fn` | Base — цикл, который делают доступным для межпоточных уведомлений. Cbs задаёт callbacks locks/conditions; id_fn возвращает ID текущего потока. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp сравнивает строки без учёта ASCII-регистра, n ограничивает длину. Strtoll читает число из s и возвращает позицию окончания через endptr; base у него задаёт систему счисления. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date получает RFC1123-текст времени tm в пределах datelen байтов. Snprintf/vsnprintf форматирует текст в buf ёмкостью buflen; format и аргументы задают содержимое. Err — код ошибки resolver. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L16250)

  **Форма вызова [`evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L16250):**

  ```lm2
  net\event\libevent\evtag_consume(input_evbuf)
  ```

  **Реализация C:** [event_tagging.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-459)

  Источник: [tag.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:16245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16245)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a2cba449e9673969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L12741)

  Закодируйте integer и сохраните его в evbuffer.

  **Форма вызова [`evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L12741):**

  ```lm2
  net\event\libevent\evtag_encode_int(input_evbuf input_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мы кодируем integer с помощью полубайтов; первый полубайт содержит количество значимых полубайтов — 1;  это позволяет нам кодировать integer длиной до 64-bit.  Эта function не зависит от порядка byte.

  </details>

  **Реализация C:** [event_tagging.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-157)

  Источник: [tag.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:12734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12734) · [tag.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:12734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12734)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b7cd4437c24492f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L12927)

  **Форма вызова [`evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L12927):**

  ```lm2
  net\event\libevent\evtag_encode_int64(input_evbuf input_number)
  ```

  **Реализация C:** [event_tagging.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-165)

  Источник: [tag.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12921)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1b1a87f01fbe8f37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15620)

  Маршалинг тегированных данных. Мы предполагаем, что все теги вставляются в их числовом порядке, так что неизвестные теги всегда будут выше известных, и мы можем просто игнорировать конец buffer событий.

  **Форма вызова [`evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15620):**

  ```lm2
  net\event\libevent\evtag_init()
  ```

  **Реализация C:** [event_tagging.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-106)

  Источник: [tag.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-55) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600) · [tag.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a73f5289c9bd4bbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L12770)

  Маршалируйте datatype, общий format следующий:

  **Форма вызова [`evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L12770):**

  ```lm2
  net\event\libevent\evtag_marshal(input_evbuf input_tag input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  номер тега: один byte; длина: переменная byte; payload: var byte

  </details>

  **Реализация C:** [event_tagging.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-262)

  Источник: [event_tagging.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-255) · [tag.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:12759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12759)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ffa2d161d62a649).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12783)

  Маршалинг для целых чисел

  **Форма вызова [`evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12783):**

  ```lm2
  net\event\libevent\evtag_marshal_int(input_evbuf input_tag input_integer)
  ```

  **Реализация C:** [event_tagging.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-282)

  Источник: [event_tagging.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-280) · [tag.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:12775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12775)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_205b92e1bfef11a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12796)

  **Форма вызова [`evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12796):**

  ```lm2
  net\event\libevent\evtag_marshal_int64(input_evbuf input_tag input_integer)
  ```

  **Реализация C:** [event_tagging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-293)

  Источник: [tag.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-102) · [Адаптер LMX: net.lm2:12788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12788)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_583aff84de5e9be8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12754)

  **Форма вызова [`evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12754):**

  ```lm2
  net\event\libevent\evtag_marshal_string(input_buf input_tag input_string)
  ```

  **Реализация C:** [event_tagging.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-305)

  Источник: [tag.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:12746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12746)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9c1736aaab7c3899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L13154)

  **Форма вызова [`evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L13154):**

  ```lm2
  net\event\libevent\evtag_payload_length(input_evbuf input_plength)
  ```

  **Реализация C:** [event_tagging.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-425)

  Источник: [tag.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13147)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_396d7e2fcea19f09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L13171)

  **Форма вызова [`evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L13171):**

  ```lm2
  net\event\libevent\evtag_peek(input_evbuf input_ptag)
  ```

  **Реализация C:** [event_tagging.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-401)

  Источник: [tag.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:13164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13164)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e67709c695dad17d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L13160)

  **Форма вызова [`evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L13160):**

  ```lm2
  net\event\libevent\evtag_peek_length(input_evbuf input_plength)
  ```

  **Реализация C:** [event_tagging.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-407)

  Источник: [tag.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13147)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ac889936f575ba73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L13194)

  Считывает datatype из buffer событий.

  **Форма вызова [`evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L13194):**

  ```lm2
  net\event\libevent\evtag_unmarshal(input_src input_ptag input_dst)
  ```

  **Реализация C:** [event_tagging.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-472)

  Источник: [event_tagging.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-469) · [tag.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:13184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7ed65270cfd88c85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L12813)

  Демаршалирование тега фиксированной длины

  **Форма вызова [`evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L12813):**

  ```lm2
  net\event\libevent\evtag_unmarshal_fixed(input_src input_need_tag input_data input_len)
  ```

  **Реализация C:** [event_tagging.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-544)

  Источник: [event_tagging.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-541) · [tag.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12801)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_aaa3fafd20049ab4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L13179)

  Демаршалирует заголовок и возвращает длину payload.

  **Результат:** -1 в случае сбоя или количество byte в оставшейся payload.

  **Форма вызова [`evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L13179):**

  ```lm2
  net\event\libevent\evtag_unmarshal_header(input_evbuf input_ptag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает ошибку, если длина payload превышает INT_MAX.

  просто демаршалирует заголовок и возвращает длину оставшихся данных

  </details>

  **Реализация C:** [event_tagging.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-443)

  Источник: [event_tagging.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-440) · [tag.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-64) · [Адаптер LMX: net.lm2:13164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13164)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6362a3562a053ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12828)

  Маршалинг для целых чисел

  **Форма вызова [`evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12828):**

  ```lm2
  net\event\libevent\evtag_unmarshal_int(input_evbuf input_need_tag input_pinteger)
  ```

  **Реализация C:** [event_tagging.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-490)

  Источник: [event_tagging.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-487) · [tag.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:12818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12818)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a2d7f8083964ed9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12842)

  **Форма вызова [`evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12842):**

  ```lm2
  net\event\libevent\evtag_unmarshal_int64(input_evbuf input_need_tag input_pinteger)
  ```

  **Реализация C:** [event_tagging.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-516)

  Источник: [tag.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:12833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12833)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a43c772f8437fa95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12856)

  **Форма вызова [`evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12856):**

  ```lm2
  net\event\libevent\evtag_unmarshal_string(input_evbuf input_need_tag input_pstring)
  ```

  **Реализация C:** [event_tagging.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-563)

  Источник: [tag.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12847)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2abf4d6ab3cef78f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15627)

  Включите отладочные оболочки вокруг текущих callback lock. Если Libevent совершает одну из нескольких распространенных ошибок lock, завершите работу с ошибкой утверждения.

  **Форма вызова [`evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15627):**

  ```lm2
  net\event\libevent\evthread_enable_lock_debugging()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы собираетесь вызвать эту function, вы должны сделать это до того, как будут выделены какие-либо lock.

  </details>

  **Реализация C:** [evthread.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-318)

  Источник: [thread.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-221) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600) · [thread.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-228) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8b61b0d604a29379).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15633)

  Старая версия (с ошибкой): она устарела; вместо этого используйте evthread_enable_log_debugging.

  **Форма вызова [`evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15633):**

  ```lm2
  net\event\libevent\evthread_enable_lock_debuging()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  версия с ошибкой для обратной совместимости

  </details>

  **Реализация C:** [evthread.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-312)

  Источник: [evthread.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-310) · [thread.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-230) · [Адаптер LMX: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_47e9edb4d787db76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L16538)

  Убедитесь, что безопасно сообщить базе событий о необходимости пробуждения из другого thread или обработчика сигналов.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L16538):**

  ```lm2
  net\event\libevent\evthread_make_base_notifiable(input_base)
  ```

  <a id="worked-capi_8fbd39dd6cbf1134"></a>
  **Пример на LMX · `evthread_make_base_notifiable`**

  Проверим, успешно ли завершился вызов `evthread_make_base_notifiable`.

  ```lm2
  int:
      status := net\event\libevent\evthread_make_base_notifiable(base)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам не нужно вызывать это вручную; настройка базы с поддержкой thread должна быть необходимой и достаточной.

  </details>

  **Реализация C:** [event.c:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3632)

  Источник: [thread.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-238) · [Адаптер LMX: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16524) · [thread.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-247) · [Адаптер LMX: net.lm2:16524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16524)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8fbd39dd6cbf1134).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15918)

  Устанавливает группу function, которые Libevent должен использовать для условных переменных. Полную информацию о требуемом callback API см. в документации для отдельных member evthread_condition_callbacks.

  **Форма вызова [`evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15918):**

  ```lm2
  net\event\libevent\evthread_set_condition_callbacks(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: если вы используете Windows или библиотеку потоков Pthreads, вам, вероятно, не следует вызывать эту function; вместо этого используйте evthread_use_windows_threads() или evthread_use_pthreads(), если можете.

  </details>

  **Реализация C:** [evthread.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-136)

  Источник: [thread.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-172) · [Адаптер LMX: net.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15910) · [thread.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-181) · [Адаптер LMX: net.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15910)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a556fca136a85654).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L11337)

  Устанавливает function для определения идентификатора thread.

  **Форма вызова [`evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L11337):**

  ```lm2
  net\event\libevent\evthread_set_id_callback(input_id_fn)
  ```

  **Реализация C:** [evthread.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-72)

  Источник: [thread.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-184) · [Адаптер LMX: net.lm2:11331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11331) · [thread.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-192) · [Адаптер LMX: net.lm2:11331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11331)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_709ef3674d9f9dea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15931)

  Устанавливает группу function, которые Libevent должен использовать для блокировки. Полную информацию о требуемом callback API см. в документации для отдельных member evthread_lock_callbacks.

  **Форма вызова [`evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L15931):**

  ```lm2
  net\event\libevent\evthread_set_lock_callbacks(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: если вы используете Windows или библиотеку потоков Pthreads, вам, вероятно, не следует вызывать эту function; вместо этого используйте evthread_use_windows_threads() или evthread_use_posix_threads(), если можете.

  </details>

  **Реализация C:** [evthread.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-93)

  Источник: [thread.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:15923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15923) · [thread.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:15923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15923)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d81d102dbff6eb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15493)

  Настраивает Libevent для использования с function блокировки Pthreads и thread ID. Недоступно, если Libevent не предназначен для использования с pthreads. Требуются библиотеки для связи с Libevent_pthreads, а также с Libevent.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15493):**

  ```lm2
  net\event\libevent\evthread_use_pthreads()
  ```

  **Реализация C:** [evthread_pthread.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_pthread.c&lang=ru#line-164)

  Источник: [thread.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-209) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446) · [thread.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_092cf97bd2a20bdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15501)

  Настраивает Libevent для использования со встроенными function блокировки и thread Windows ID. Недоступно, если Libevent не создан для Windows.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15501):**

  ```lm2
  net\event\libevent\evthread_use_windows_threads()
  ```

  **Реализация C:** [evthread_win32.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_win32.c&lang=ru#line-300)

  Источник: [thread.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-196) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446) · [thread.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4dbe4e7338806cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L10393)

  Как strcasecmp, но всегда сравнивает символы в независимом от локали ASCII. Это полезно, если вы обрабатываете данные в протоколах на основе ASCII.

  **Форма вызова [`evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L10393):**

  ```lm2
  net\event\libevent\evutil_ascii_strcasecmp(input_str1 input_str2)
  ```

  **Реализация C:** [evutil.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2394)

  Источник: [util.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-658) · [Адаптер LMX: net.lm2:10385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10385) · [util.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:10385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10385)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7a38afe9be0d1fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L11512)

  Как и strncasecmp, но всегда сравнивает символы в независимом от локали ASCII. Это полезно, если вы обрабатываете данные в протоколах на основе ASCII.

  **Форма вызова [`evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L11512):**

  ```lm2
  net\event\libevent\evutil_ascii_strncasecmp(input_str1 input_str2 input_n)
  ```

  **Реализация C:** [evutil.c:2408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2408)

  Источник: [util.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-663) · [Адаптер LMX: net.lm2:11502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11502) · [util.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-667) · [Адаптер LMX: net.lm2:11502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11502)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_83d0fce86cd0ec42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L11975)

  Отформатируйте string даты, используя format RFC 1123  (используется в HTTP). Если `tm` равен NULL, будет использоваться текущее системное время. Будет возвращено количество записанных символов. Следует проверить, меньше ли return value, чем `datelen`, чтобы проверить, усечен ли результат или нет.

  **Форма вызова [`evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L11975):**

  ```lm2
  net\event\libevent\evutil_date_rfc1123(input_date input_datelen input_tm)
  ```

  **Реализация C:** [evutil_time.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-184)

  Источник: [util.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:11963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11963) · [util.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:11963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11963)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_91ea42019e662938).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L11444)

  **Форма вызова [`evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L11444):**

  ```lm2
  net\event\libevent\evutil_gai_strerror(input_err)
  ```

  **Реализация C:** [evutil.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1640)

  Источник: [util.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-816) · [Адаптер LMX: net.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11432)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6270ba290809579f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ea967dcaf7a05d6e)

  Замена snprintf для обеспечения согласованного поведения на платформах, для которых return value snprintf не соответствует C99.

  **Форма вызова `evutil_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [evutil.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1859)

  Источник: [util.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-593) · [Описание LMX: network_extra_libevent.lmx:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=ru#line-629) · [util.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-597) · [Описание LMX: network_extra_libevent.lmx:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=ru#line-629)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ea967dcaf7a05d6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L11615)

  Анализируйте битовое значение 64 из string. argument такие же, как и для стртола.

  **Форма вызова [`evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L11615):**

  ```lm2
  net\event\libevent\evutil_strtoll(input_s input_endptr input_base)
  ```

  **Реализация C:** [evutil.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-465)

  Источник: [util.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:11605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11605) · [util.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-582) · [Адаптер LMX: net.lm2:11605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11605)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b0a116c36fc022a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L11993)

  Замена vsnprintf для обеспечения согласованного поведения на платформах, для которых return value snprintf не соответствует C99.

  **Форма вызова [`evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L11993):**

  ```lm2
  net\event\libevent\evutil_vsnprintf(input_buf input_buflen input_format input_ap)
  ```

  **Реализация C:** [evutil.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1870)

  Источник: [util.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11980) · [util.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11980)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b363b678e23e8c46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `timer`, `flags` | Timer — объект монотонных часов; flags выбирает требуемый способ получения времени. |
| `tv`, `tz` | Gettimeofday записывает текущее время в tv; tz передаётся как NULL. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L15338)

  Настройте структуру evutil_monotonic_timer; flag могут включать EV_MONOT_PRECISE и EV_MONOT_FALLBACK.

  **Форма вызова [`evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L15338):**

  ```lm2
  net\event\libevent\evutil_configure_monotonic_time(input_timer input_flags)
  ```

  <a id="worked-capi_bce747e11186a060"></a>
  **Пример на LMX · `evutil_configure_monotonic_time`**

  Сверим ответ `evutil_configure_monotonic_time` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\event\libevent\evutil_configure_monotonic_time(timer flags)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройте структуру evutil_monotonic_timer для первоначального использования.

  </details>

  **Реализация C:** [evutil_time.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-279)

  Источник: [evutil_time.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-275) · [util.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-357) · [Адаптер LMX: net.lm2:15329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15329)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bce747e11186a060).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L15367)

  **Форма вызова [`evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L15367):**

  ```lm2
  net\event\libevent\evutil_gettimeofday(input_tv input_tz)
  ```

  **Реализация C:** [evutil_time.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-72)

  Источник: [util.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-590) · [Адаптер LMX: net.lm2:15360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15360)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c6c93794ab16fb9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop читает двоичный src и пишет текст в dst ёмкостью len байтов. Pton делает обратное; af выбирает IPv4/IPv6. Pton_scope дополнительно возвращает индекс интерфейса через indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port читает str и заполняет out; outlen передаёт ёмкость и возвращает размер адреса. Compare сравнивает sa1/sa2, учитывая порт при include_port. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L11830)

  Замена inet_ntop для платформ, на которых он отсутствует.

  **Форма вызова [`evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L11830):**

  ```lm2
  net\event\libevent\evutil_inet_ntop(input_af input_src input_dst input_len)
  ```

  **Реализация C:** [evutil.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1897)

  Источник: [util.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-612) · [Адаптер LMX: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11818) · [util.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-614) · [Адаптер LMX: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11818)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_83122e5f5e694a8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L11796)

  Замена inet_pton для платформ, на которых он отсутствует.

  **Форма вызова [`evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L11796):**

  ```lm2
  net\event\libevent\evutil_inet_pton(input_af input_src input_dst)
  ```

  **Реализация C:** [evutil.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2029)

  Источник: [util.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-621) · [Адаптер LMX: net.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11786) · [util.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11786)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0f48d0187b6062ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L11813)

  Вариант inet_pton, который также анализирует области IPv6. Публичный для модульных тестов. Нет причин звонить сюда напрямую.

  **Форма вызова [`evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L11813):**

  ```lm2
  net\event\libevent\evutil_inet_pton_scope(input_af input_src input_dst input_indexp)
  ```

  **Реализация C:** [evutil.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1993)

  Источник: [util.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-615) · [Адаптер LMX: net.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11801) · [util.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-619) · [Адаптер LMX: net.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11801)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8b3421b0ba1e7d23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L11656)

  Анализируйте адрес IPv4 или IPv6 с необязательным портом из string.

  **Результат:** -1, если адрес сформирован неправильно, если порт находится вне диапазона или если out недостаточно велик для хранения результата.  В противном случае в случае успеха возвращается 0.

  **Форма вызова [`evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L11656):**

  ```lm2
  net\event\libevent\evutil_parse_sockaddr_port(input_str input_out input_outlen)
  ```

  <a id="worked-capi_581fac0b0e0521b3"></a>
  **Пример на LMX · `evutil_parse_sockaddr_port`**

  Проверим, успешно ли завершился вызов `evutil_parse_sockaddr_port`.

  ```lm2
  int:
      status := net\event\libevent\evutil_parse_sockaddr_port(str givenOut outlen)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Признанные format:
  - [IPv6Address]:port
  - [IPv6Address]
  - IPv6Address
  - IPv4Address:port
  - IPv4Address

  Если порт не указан, в выходных данных устанавливается порт 0.

  </details>

  **Реализация C:** [evutil.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2141)

  Источник: [util.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-626) · [Адаптер LMX: net.lm2:11642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11642) · [util.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-647) · [Адаптер LMX: net.lm2:11642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11642)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_581fac0b0e0521b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12098)

  Сравните два sockaddr; верните 0, если они равны, или меньше 0, если sa1 предшествует sa2, или больше 0, если sa1 следует за sa2. Если include_port соответствует истине, учитывайте не только address, но и порт. Реализовано только для address AF_INET и AF_INET6. Не гарантируется, что порядок будет оставаться одинаковым в разных версиях Libevent.

  **Форма вызова [`evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12098):**

  ```lm2
  net\event\libevent\evutil_sockaddr_cmp(input_sa1 input_sa2 input_include_port)
  ```

  **Реализация C:** [evutil.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2277)

  Источник: [util.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-649) · [Адаптер LMX: net.lm2:12087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12087) · [util.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-655) · [Адаптер LMX: net.lm2:12087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12087)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_24c991a7dcfeb968).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes подмешивает datlen входных байтов dat. Get_bytes заполняет buf n случайными байтами. Fname задаёт файл источника случайности.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L11668)

  Заполните генератор случайных чисел дополнительными случайными byte.

  **Форма вызова [`evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L11668):**

  ```lm2
  net\event\libevent\evutil_secure_rng_add_bytes(input_dat input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам почти никогда не понадобится вызывать эту function; должно быть достаточно вызвать evutil_secure_rng_init() или позволить Libevent позаботиться о вызове evutil_secure_rng_init() самостоятельно.

  Если вы вызываете эту function как _replacement_ для обычных источников энтропии, вам необходимо быть уверенным, что ваши входные данные содержат довольно большое количество сильной энтропии.  Сделать это чрезвычайно сложно: большинство людей, которые пытаются это сделать, ошибаются.  Берегись!

  </details>

  **Реализация C:** [evutil_rand.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-195)

  Источник: [util.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-866) · [Адаптер LMX: net.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11661) · [util.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-881) · [Адаптер LMX: net.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11661)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d53deee1c94b84f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L11958)

  Сгенерируйте n byte защищенных псевдослучайных данных и сохраните их в buf.

  **Форма вызова [`evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L11958):**

  ```lm2
  net\event\libevent\evutil_secure_rng_get_bytes(input_buf input_n)
  ```

  <a id="worked-capi_7ea7fc027bff4e9c"></a>
  **Пример на LMX · `evutil_secure_rng_get_bytes`**

  Посчитаем вызовы `evutil_secure_rng_get_bytes` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\event\libevent\evutil_secure_rng_get_bytes(buf n)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Текущие версии Libevent используют генератор случайных чисел на основе ARC4, задаваемый с использованием источника энтропии платформы (/dev/urandom в Unix-подобных системах; CryptGenRandom в Windows).  На самом деле это не так безопасно, как должно быть: ARC4 — довольно паршивый шифр, а текущая реализация обеспечивает лишь элементарную устойчивость к предсказанию и обратному отслеживанию.  Не используйте это для серьезных криптографических приложений.

  </details>

  **Реализация C:** [evutil_rand.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-188)

  Источник: [util.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-818) · [Адаптер LMX: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11951) · [util.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11951)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7ea7fc027bff4e9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15507)

  При необходимости заполните безопасный генератор случайных чисел и верните 0 в случае успеха или -1 в случае неудачи.

  **Форма вызова [`evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15507):**

  ```lm2
  net\event\libevent\evutil_secure_rng_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно вызывать более одного раза; он все равно вернет 0, если RNG был успешно заполнен, и -1, если его невозможно заполнить.

  Обычно вам не нужно вызывать эту function из вашего собственного кода; Libevent самостоятельно заполнит RNG, когда ему понадобятся хорошие случайные числа.  Вам нужно вызывать его только в том случае, если (а) вы хотите double-проверить, что один из method заполнения действительно удался, или (б) вы планируете удалить возможность заполнения (путем chrooting, удаления возможностей или чего-то еще), и вы хотите убедиться, что заполнение произойдет до того, как ваша программа потеряет возможность это делать.

  </details>

  **Реализация C — варианты исходников:** [evutil_rand.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-53) · [evutil_rand.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-169)

  Источник: [util.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-830) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446) · [util.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-847) · [Адаптер LMX: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15446)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6ce38afd1989eccb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L15662)

  Задайте имя файла, которое будет использоваться вместо /dev/urandom для заполнения безопасного PRNG. Возвращает 0 в случае успеха и -1 в случае неудачи.

  **Форма вызова [`evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L15662):**

  ```lm2
  net\event\libevent\evutil_secure_rng_set_urandom_device_file(input_fname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function перед вызовом любой другой function инициализации или RNG.

  (Эта string будет скопирована внутрь _NOT_. Не освобождайте ее, пока работает какой-либо пользователь защищенного RNG. Не передавайте сюда ничего, кроме реального файла /dev/...random устройства, иначе вы можете потерять безопасность.)

  Этот API нестабильен и может измениться в будущей версии libevent.

  Этот файл имеет наш безопасный код PRNG.  На платформах, где есть arc4random(), мы просто используем это.  В противном случае мы включаем arc4random.c как набор статических function и слегка оборачиваем его.  Мы не раскрываем API arc4random*(), потому что А) они не находятся в нашем namespace и Б) нехорошо называть свои API в честь их реализации.  Мы храним их в отдельном файле, чтобы другие люди могли вырвать их и использовать для чего угодно.

  </details>

  **Реализация C — варианты исходников:** [evutil_rand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-47) · [evutil_rand.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-158)

  Источник: [evutil_rand.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-27) · [util.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=ru#line-849) · [Адаптер LMX: net.lm2:15656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15656)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_57a86b6e7f97c3ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
