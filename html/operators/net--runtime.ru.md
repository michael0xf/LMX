# Буферы, таймеры и системные службы

Буферы, таймеры и системные службы — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сетевому циклу нужны буферы, очереди, таймеры и сведения об ошибках. Эти операции обслуживают общую инфраструктуру обмена: выделяют состояние, планируют время следующего шага и освобождают завершённые ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-runtime"></a>
## Буферы, таймеры и системные службы

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

`details`, `result`, `err` — Details задаёт сообщение Cute Net failure; result проверяется через is_error. Err — код lwIP для преобразования в errno или текст. Success и запрос версии ENet аргументов не принимают.

- [`net\cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L3813)

  **Форма вызова [`cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L3813):**

  ```lm2
  net\cute_net\cn_error_failure(input_details)
  ```

  **Реализация в заголовке:** [cute_net.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3808)

  Источник: [cute_net.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3808)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_819d63a9f80afa8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L4195)

  **Форма вызова [`cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L4195):**

  ```lm2
  net\cute_net\cn_error_success()
  ```

  **Реализация в заголовке:** [cute_net.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4190)

  Источник: [cute_net.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4190)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_06b89b8b3690784a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L3762)

  **Форма вызова [`cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L3762):**

  ```lm2
  net\cute_net\cn_is_error(input_result)
  ```

  **Реализация в заголовке:** [cute_net.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:3757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3757)

  Источник: [cute_net.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:3757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3757)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_53e1bb4634ea748a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L9195)

  Предоставляет связанную версию библиотеки ENet.

  **Результат:** номер версии

  **Форма вызова [`enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L9195):**

  ```lm2
  net\enet\enet_linked_version()
  ```

  <a id="worked-capi_e9f8f3732a9cfb93"></a>
  **Пример на LMX · `enet_linked_version`**

  Соберём входные данные для `enet_linked_version` в одном описании метода.

  ```lm2
  ReadEnetLinkedVersion:
      return: net\enet\ENetVersion
      run:
          return: net\enet\enet_linked_version()
  ```

  При вызове `run` получим значение типа `ENetVersion`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [callbacks.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-32)

  Источник: [enet.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9188) · [enet.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9188)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_e9f8f3732a9cfb93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:480 (enet: enet_linked_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9188)

- [`net\err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L18992)

  **Форма вызова [`err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L18992):**

  ```lm2
  net\lwip\err_to_errno(input_err)
  ```

  Источник: [err.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:18987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18987)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3e31f01f279eae09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L18983)

  **Форма вызова [`lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L18983):**

  ```lm2
  net\lwip\lwip_strerr(input_err)
  ```

  Источник: [err.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1e67ba3633783fca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `version`, `inits` | Version задаёт версию ENet API; inits содержит callbacks выделения/освобождения памяти и обработки нехватки памяти. |
| `ifindex`, `ifname`, `result`, `bufsize`, `number`, `buffer`, `token`, `n` | Index-to-name записывает ifname, name-to-index читает его. Itoa форматирует number в result ёмкостью bufsize байтов. Strnstr/strnistr ищет token в первых n байтах buffer. |
| `head`, `tail`, `buf`, `dataptr`, `len`, `size` | Head/tail соединяют netbuf-цепочки. Data возвращает указатель текущего участка через dataptr и его длину через len; ref связывает buf с size байтами dataptr. First/next меняет текущий участок. |
| `proto`, `name`, `sys` | Proto/sys содержит выводимые счётчики; name задаёт подпись группы протокола. |
| `sem`, `mutex`, `count`, `timeout`, `ms`, `pval` | Sem/mutex — объект синхронизации; count задаёт начальное состояние semaphore. Timeout и ms измеряются в миллисекундах; нулевой timeout ждёт без ограничения. Unprotect восстанавливает состояние pval, полученное от protect. |

- [`net\enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L9235)

  Отключает ENet глобально. Должен вызываться при выходе из программы, инициализировавшей ENet.

  **Форма вызова [`enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L9235):**

  ```lm2
  net\enet\enet_deinitialize()
  ```

  **Реализация C — варианты исходников:** [unix.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-73) · [win32.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-38)

  Источник: [enet.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:9230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9230) · [enet.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:9230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d687bcd92a334e83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:474 (enet: enet_deinitialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:9230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9230)

- [`net\enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L9219)

  Инициализирует ENet глобально. Должен быть вызван перед использованием любых function в ENet.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L9219):**

  ```lm2
  net\enet\enet_initialize()
  ```

  **Реализация C — варианты исходников:** [unix.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-67) · [win32.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-16)

  Источник: [enet.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:9212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9212) · [enet.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:9212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9212)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_0999b4a7787886f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:459 (enet: enet_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:9212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9212)

- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L8727)

  Инициализирует ENet глобально и предоставляет переопределяемые пользователем callback. Должен быть вызван перед использованием любых function в ENet. Не используйте enet_initialize(), если вы используете этот вариант. Убедитесь, что structure ENetCallbacks обнулена, чтобы любые дополнительные callback, добавленные в будущих версиях, были правильно проигнорированы.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L8727):**

  ```lm2
  net\enet\enet_initialize_with_callbacks(input_version input_inits)
  ```

  **Реализация C:** [callbacks.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-11)

  Источник: [enet.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:8715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8715) · [enet.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-468) · [Адаптер LMX: net.lm2:8715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8715)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f2b4f130166b8ba7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:468 (enet: enet_initialize_with_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-468) · [Адаптер LMX: net.lm2:8715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8715)

- [`net\lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L23556)

  Использовать специальную воспроизводимую версию rand() для нечетких тестов?

  **Форма вызова [`lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L23556):**

  ```lm2
  net\lwip\lwip_fuzz_rand()
  ```

  Источник: [arch.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=ru#line-385) · [Адаптер LMX: net.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550) · [arch.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9c006489c5b24766).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L23375)

  **Форма вызова [`lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L23375):**

  ```lm2
  net\lwip\lwip_if_indextoname(input_ifindex input_ifname)
  ```

  Источник: [if_api.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:23368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23368)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe891894cfd73e9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L18800)

  **Форма вызова [`lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L18800):**

  ```lm2
  net\lwip\lwip_if_nametoindex(input_ifname)
  ```

  Источник: [if_api.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=ru#line-57) · [Адаптер LMX: net.lm2:18795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d280d3375f0e4b2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_init`](../../docs/core_catalog/bindings/net.lm2#L23666)

  Инициализация модулей

  **Форма вызова [`lwip_init`](../../docs/core_catalog/bindings/net.lm2#L23666):**

  ```lm2
  net\lwip\lwip_init()
  ```

  **Реализация C:** [init.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finit.c&lang=ru#line-342)

  Источник: [init.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [init.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a3848ee657db89c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L19983)

  Это может быть #определено для itoa() или snprintf(result, bufsize, "%d", Number) в зависимости от вашей платформы.

  **Форма вызова [`lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L19983):**

  ```lm2
  net\lwip\lwip_itoa(input_result input_bufsize input_number)
  ```

  **Реализация C:** [def.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-222)

  Источник: [def.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:19974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19974) · [def.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:19974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19974)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a5ff621174d189d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L19186)

  Это может быть #определено для strnistr() в зависимости от вашей платформы.

  **Форма вызова [`lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L19186):**

  ```lm2
  net\lwip\lwip_strnistr(input_buffer input_token input_n)
  ```

  **Реализация C:** [def.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-128)

  Источник: [def.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b7f012a70b2ead63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L19194)

  Это может быть #определено для strnstr() в зависимости от вашей платформы.

  **Форма вызова [`lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L19194):**

  ```lm2
  net\lwip\lwip_strnstr(input_buffer input_token input_n)
  ```

  **Реализация C:** [def.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-105)

  Источник: [def.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_53dca5ee3d28554f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24205)

  **Форма вызова [`netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24205):**

  ```lm2
  net\lwip\netbuf_chain(input_head input_tail)
  ```

  Источник: [netbuf.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:24199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24199)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eca6672811c8f4e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L20623)

  **Форма вызова [`netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L20623):**

  ```lm2
  net\lwip\netbuf_data(input_buf input_dataptr input_len)
  ```

  Источник: [netbuf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:20614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20614)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_962fee5476d1c7ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L24185)

  **Форма вызова [`netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L24185):**

  ```lm2
  net\lwip\netbuf_delete(input_buf)
  ```

  Источник: [netbuf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b6580e29311a747d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L24190)

  **Форма вызова [`netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L24190):**

  ```lm2
  net\lwip\netbuf_first(input_buf)
  ```

  Источник: [netbuf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:24181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_075ad22dedd9fce6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L23511)

  function сетевого buffer:

  **Форма вызова [`netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L23511):**

  ```lm2
  net\lwip\netbuf_new()
  ```

  Источник: [netbuf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:23505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23505) · [netbuf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:23505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23505)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f21d2c06975cb73a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L24177)

  **Форма вызова [`netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L24177):**

  ```lm2
  net\lwip\netbuf_next(input_buf)
  ```

  Источник: [netbuf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:24172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24172)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ec275e8d8faa3d80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L20609)

  **Форма вызова [`netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L20609):**

  ```lm2
  net\lwip\netbuf_ref(input_buf input_dataptr input_size)
  ```

  Источник: [netbuf.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20600)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f685b13f3d0e5a82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display`](../../docs/core_catalog/bindings/net.lm2#L23741)

  Отображение статистики

  **Форма вызова [`stats_display`](../../docs/core_catalog/bindings/net.lm2#L23741):**

  ```lm2
  net\lwip\stats_display()
  ```

  **Реализация C:** [stats.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-147)

  Источник: [stats.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [stats.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bd7f92798e4874c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L22544)

  **Форма вызова [`stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L22544):**

  ```lm2
  net\lwip\stats_display_proto(input_proto input_name)
  ```

  **Реализация C:** [stats.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-64)

  Источник: [stats.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:22538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22538)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d20c7c752dc413df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L24589)

  **Форма вызова [`stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L24589):**

  ```lm2
  net\lwip\stats_display_sys(input_sys)
  ```

  **Реализация C:** [stats.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-131)

  Источник: [stats.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:24585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24585)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9a20318f3b938bea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_init`](../../docs/core_catalog/bindings/net.lm2#L23747)

  Статистика инициализации

  **Форма вызова [`stats_init`](../../docs/core_catalog/bindings/net.lm2#L23747):**

  ```lm2
  net\lwip\stats_init()
  ```

  **Реализация C:** [stats.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-53)

  Источник: [stats.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-309) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [stats.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-310) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f3748e20a5b3694e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L23547)

  sys_prot_t sys_arch_protect(void)

  **Форма вызова [`sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L23547):**

  ```lm2
  net\lwip\sys_arch_protect()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта дополнительная function выполняет защиту критической области "fast" и возвращает предыдущий уровень защиты. Эта function вызывается только во время очень коротких критических областей. Встроенная система, поддерживающая драйверы на основе ISR, возможно, захочет реализовать эту function путем отключения прерываний. Системы, основанные на задачах, возможно, захотят реализовать это, используя mutex или отключив постановку задач. Эта function должна поддерживать рекурсивные вызовы из одной и той же задачи или прерывания. Другими словами, sys_arch_protect() можно вызвать уже защищенным. В этом случае return value указывает, что оно уже защищено.

  sys_arch_protect() требуется только в том случае, если ваш порт поддерживает операционную систему.

  </details>

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-140) · [port/sys_arch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-787) · [win32/sys_arch.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-164)

  Источник: [sys_arch.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-772) · [sys.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:23541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23541)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b01eb6845331da9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L23077)

  semaphore основаны на 1, поскольку RAM инициализируется как 0, что будет допустимо.

  **Результат:** SYS_ARCH_TIMEOUT при timeout, любое другое значение при успехе

  **Форма вызова [`sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L23077):**

  ```lm2
  net\lwip\sys_arch_sem_wait(input_sem input_timeout)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-283) · [port/sys_arch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-554) · [win32/sys_arch.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-288)

  Источник: [sys_arch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Ftest%2Funit%2Farch%2Fsys_arch.c&lang=ru#line-96) · [sys.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-202) · [Адаптер LMX: net.lm2:23068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23068)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_24ff033e527926f4).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L25240)

  void sys_arch_unprotect(sys_prot_t pval)

  **Форма вызова [`sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L25240):**

  ```lm2
  net\lwip\sys_arch_unprotect(input_pval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта дополнительная function выполняет набор "fast" защиты критической области до значения, указанного в pval. Дополнительную информацию смотрите в документации по sys_arch_protect(). Эта function требуется только в том случае, если ваш порт поддерживает операционную систему.

  </details>

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-165) · [port/sys_arch.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-814) · [win32/sys_arch.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-183)

  Источник: [sys_arch.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-806) · [sys.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:25235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25235)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5e558bcc9f8ac685).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_init`](../../docs/core_catalog/bindings/net.lm2#L23752)

  **Форма вызова [`sys_init`](../../docs/core_catalog/bindings/net.lm2#L23752):**

  ```lm2
  net\lwip\sys_init()
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-109) · [port/sys_arch.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-762) · [win32/sys_arch.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-223)

  Источник: [sys.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-434) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [sys.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_70f6adfc0f1d0923).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_jiffies`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db6dc9cb9846d4fb)

  Тики/дрожания с момента включения питания.

  **Форма вызова `sys_jiffies`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-132) · [port/sys_arch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-750) · [win32/sys_arch.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-137)

  Источник: [sys.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-442) · [Описание LMX: control_extra_lwip.lmx:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1262) · [sys.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-445) · [Описание LMX: control_extra_lwip.lmx:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1262)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_db6dc9cb9846d4fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L25392)

  Поспать несколько мс. timeout не обрабатываются во время сна.

  **Форма вызова [`sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L25392):**

  ```lm2
  net\lwip\sys_msleep(input_ms)
  ```

  **Реализация C:** [sys.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=ru#line-135)

  Источник: [sys.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=ru#line-129) · [sys.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-262) · [Адаптер LMX: net.lm2:25387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25387)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_80bd15115e920c42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L24752)

  **Форма вызова [`sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L24752):**

  ```lm2
  net\lwip\sys_mutex_lock(input_mutex)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-214) · [port/sys_arch.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-648) · [win32/sys_arch.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-371)

  Источник: [sys.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3a1a17bd4483e701).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L24730)

  Создать новый mutex

  **Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

  **Форма вызова [`sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L24730):**

  ```lm2
  net\lwip\sys_mutex_new(input_mutex)
  ```

  <a id="worked-capi_99239eb2c34ee346"></a>
  **Пример на LMX · `sys_mutex_new`**

  Вызовем `sys_mutex_new` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\lwip\err_t: observed := net\lwip\sys_mutex_new(mutex)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-200) · [port/sys_arch.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-630) · [win32/sys_arch.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-332)

  Источник: [sys_arch.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-198) · [sys.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24723)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_99239eb2c34ee346).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24757)

  **Форма вызова [`sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24757):**

  ```lm2
  net\lwip\sys_mutex_set_invalid(input_mutex)
  ```

  Источник: [sys.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-167) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_52b65579d984d10b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L24762)

  **Форма вызова [`sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L24762):**

  ```lm2
  net\lwip\sys_mutex_unlock(input_mutex)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-225) · [port/sys_arch.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-656) · [win32/sys_arch.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-384)

  Источник: [sys.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a72fac059250d58a).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L24739)

  **Форма вызова [`sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L24739):**

  ```lm2
  net\lwip\sys_mutex_valid(input_mutex)
  ```

  Источник: [sys.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:24734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24734) · [sys.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:24734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24734)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_209d7e1a46008e60).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_now`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a863350c59bb80f6)

  Время

  **Форма вызова `sys_now`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-125) · [port/sys_arch.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-736) · [win32/sys_arch.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-143)

  Источник: [sys_arch.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-734) · [sys.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-453) · [Описание LMX: control_extra_lwip.lmx:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1294)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a863350c59bb80f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L23090)

  **Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

  **Форма вызова [`sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L23090):**

  ```lm2
  net\lwip\sys_sem_new(input_sem input_count)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-249) · [port/sys_arch.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-484) · [win32/sys_arch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-240)

  Источник: [sys.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-180) · [Адаптер LMX: net.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23082) · [sys.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23082)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2def166d35437e7a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24785)

  **Форма вызова [`sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24785):**

  ```lm2
  net\lwip\sys_sem_set_invalid(input_sem)
  ```

  Источник: [sys.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-239) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-246) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e1d0ceb7cdca95fa).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L24790)

  **Форма вызова [`sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L24790):**

  ```lm2
  net\lwip\sys_sem_signal(input_sem)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-270) · [port/sys_arch.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-589) · [win32/sys_arch.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-319)

  Источник: [sys.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-196) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5053e23d837036d9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L24772)

  **Форма вызова [`sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L24772):**

  ```lm2
  net\lwip\sys_sem_valid(input_sem)
  ```

  Источник: [sys.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:24767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24767) · [sys.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-236) · [Адаптер LMX: net.lm2:24767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24767)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1d84b6040dc76b8d).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `size`, `count`, `memory`, `mem`, `m` | Malloc/calloc выделяет size байтов либо count элементов по size байтов. Trim меняет размер mem; free освобождает соответствующий участок memory/mem/m. |
| `type`, `file`, `line` | Memp type выбирает pool объектов фиксированного размера; file/line отмечают место выделения для диагностики. |
| `buf`, `mutex`, `sem` | Buf — netbuf, для которого alloc/free создаёт/освобождает payload. Mutex/sem — освобождаемый объект синхронизации. |
| `name`, `index` | Stats_display читает статистику mem; name подписывает память, index выбирает номер pool. |

- [`net\enet_free`](../../docs/core_catalog/bindings/net.lm2#L9244)

  **Форма вызова [`enet_free`](../../docs/core_catalog/bindings/net.lm2#L9244):**

  ```lm2
  net\enet\enet_free(input_arg1)
  ```

  **Реализация C:** [callbacks.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-49)

  Источник: [callbacks.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-22) · [Адаптер LMX: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9240) · [callbacks.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d538aad89a218910).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: callbacks.h:22 (enet: enet_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-22) · [Адаптер LMX: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9240)

- [`net\enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L9377)

  **Форма вызова [`enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L9377):**

  ```lm2
  net\enet\enet_malloc(input_arg1)
  ```

  **Реализация C:** [callbacks.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-38)

  Источник: [callbacks.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-17) · [Адаптер LMX: net.lm2:9372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9372) · [callbacks.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-21) · [Адаптер LMX: net.lm2:9372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9372)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_6934a297d9649cfd).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: callbacks.h:21 (enet: enet_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-21) · [Адаптер LMX: net.lm2:9372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9372)

- [`net\mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L19125)

  Непрерывно выделяет достаточно места для object-счетчиков, размер каждого из которых составляет byte memory, и возвращает pointer на выделенную memory.

  **Результат:** pointer на выделенную memory/pointer NULL в случае ошибки

  **Форма вызова [`mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L19125):**

  ```lm2
  net\lwip\mem_calloc(input_count input_size)
  ```

  <a id="worked-capi_c6d6a60caddff84e"></a>
  **Пример на LMX · `mem_calloc`**

  Сохраним адрес, возвращённый `mem_calloc`, и проверим его перед обращением к данным.

  ```lm2
  @: address := net\lwip\mem_calloc(count size)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенная memory заполняется byte нулевого значения.

  </details>

  **Реализация C — варианты исходников:** [mem.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-969) · [mem.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-986)

  Источник: [mem.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-975) · [mem.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:19115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19115)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c6d6a60caddff84e).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mem_free`](../../docs/core_catalog/bindings/net.lm2#L23828)

  **Форма вызова [`mem_free`](../../docs/core_catalog/bindings/net.lm2#L23828):**

  ```lm2
  net\lwip\mem_free(input_mem)
  ```

  **Реализация C — варианты исходников:** [mem.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-215) · [mem.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-295) · [mem.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-604)

  Источник: [mem.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:23824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23824) · [mem.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_439a7381a42e9d3b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23820)

  **Форма вызова [`mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23820):**

  ```lm2
  net\lwip\mem_free_callback(input_m)
  ```

  Источник: [tcpip.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:23815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23815)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4f0f881c014efef).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mem_init`](../../docs/core_catalog/bindings/net.lm2#L23683)

  **Форма вызова [`mem_init`](../../docs/core_catalog/bindings/net.lm2#L23683):**

  ```lm2
  net\lwip\mem_init()
  ```

  **Реализация C — варианты исходников:** [mem.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-161) · [mem.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-503)

  Источник: [mem.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a865ab7c4b82827b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L19134)

  **Форма вызова [`mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L19134):**

  ```lm2
  net\lwip\mem_malloc(input_size)
  ```

  **Реализация C — варианты исходников:** [mem.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-194) · [mem.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-238) · [mem.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-818)

  Источник: [mem.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19129) · [mem.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-188)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cbe7736a80237456).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mem_trim`](../../docs/core_catalog/bindings/net.lm2#L19897)

  **Форма вызова [`mem_trim`](../../docs/core_catalog/bindings/net.lm2#L19897):**

  ```lm2
  net\lwip\mem_trim(input_mem input_size)
  ```

  **Реализация C — варианты исходников:** [mem.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-170) · [mem.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-686)

  Источник: [mem.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:19890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19890) · [mem.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-678)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1643c0af6b43b612).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\memp_free`](../../docs/core_catalog/bindings/net.lm2#L19806)

  Поместите элемент обратно в его пул.

  **Форма вызова [`memp_free`](../../docs/core_catalog/bindings/net.lm2#L19806):**

  ```lm2
  net\lwip\memp_free(input_type input_mem)
  ```

  **Реализация C:** [memp.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-420)

  Источник: [memp.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-413) · [memp.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:19799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19799)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ee5a71cf5d3ada7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\memp_init`](../../docs/core_catalog/bindings/net.lm2#L23689)

  Инициализирует встроенные пулы lwIP. Связанные function: memp_malloc, memp_free

  **Форма вызова [`memp_init`](../../docs/core_catalog/bindings/net.lm2#L23689):**

  ```lm2
  net\lwip\memp_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вырезает memp_memory в связанные списки для каждого type пула.

  </details>

  **Реализация C:** [memp.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-224)

  Источник: [memp.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-217) · [memp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0752c30bcd369819).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L19154)

  **Форма вызова [`memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L19154):**

  ```lm2
  net\lwip\memp_malloc(input_type)
  ```

  Источник: [memp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:19149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19149)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3c6ce8233a3e4a1c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L19794)

  **Форма вызова [`memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L19794):**

  ```lm2
  net\lwip\memp_malloc_fn(input_type input_file input_line)
  ```

  **Реализация C:** [memp.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-339)

  Источник: [memp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:19785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19785)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c34b2a1a395fafed).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20635)

  **Форма вызова [`netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20635):**

  ```lm2
  net\lwip\netbuf_alloc(input_buf input_size)
  ```

  Источник: [netbuf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20628)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7bd11d13b0541704).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24195)

  **Форма вызова [`netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24195):**

  ```lm2
  net\lwip\netbuf_free(input_buf)
  ```

  Источник: [netbuf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3d15ad666277e384).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L22522)

  **Форма вызова [`stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L22522):**

  ```lm2
  net\lwip\stats_display_mem(input_mem input_name)
  ```

  **Реализация C:** [stats.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-105)

  Источник: [stats.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:22516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22516)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2c2cc174bd8ab8bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L22533)

  **Форма вызова [`stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L22533):**

  ```lm2
  net\lwip\stats_display_memp(input_mem input_index)
  ```

  **Реализация C:** [stats.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-116)

  Источник: [stats.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-479) · [Адаптер LMX: net.lm2:22527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22527)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3e1c0bbbca1f3803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L24747)

  **Форма вызова [`sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L24747):**

  ```lm2
  net\lwip\sys_mutex_free(input_mutex)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-236) · [port/sys_arch.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-664) · [win32/sys_arch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-356)

  Источник: [sys.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-155) · [Адаптер LMX: net.lm2:24743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_49382c0187396a41).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L24780)

  **Форма вызова [`sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L24780):**

  ```lm2
  net\lwip\sys_sem_free(input_sem)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-310) · [port/sys_arch.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-616) · [win32/sys_arch.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-272)

  Источник: [sys.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:24776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_74dac9b2ba17e33b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `list`, `position`, `data`, `dataFirst`, `dataLast` | List — ENet-список. Insert помещает data перед position; move переносит диапазон dataFirst…dataLast перед position. Remove удаляет элемент position. |
| `mbox`, `size`, `msg`, `timeout` | Mbox — очередь сообщений ёмкостью size элементов. Post передаёт указатель msg; fetch возвращает его через msg. Timeout — миллисекунды ожидания, ноль означает неограниченное ожидание. |

- [`net\enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L9310)

  **Форма вызова [`enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L9310):**

  ```lm2
  net\enet\enet_list_clear(input_arg1)
  ```

  **Реализация C:** [list.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-14)

  Источник: [list.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-23) · [Адаптер LMX: net.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9306) · [list.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d53b4e0c569f3d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:23 (enet: enet_list_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-23) · [Адаптер LMX: net.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9306)

- [`net\enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L8539)

  **Форма вызова [`enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L8539):**

  ```lm2
  net\enet\enet_list_insert(input_arg1 input_arg2)
  ```

  **Реализация C:** [list.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-21)

  Источник: [list.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-25) · [Адаптер LMX: net.lm2:8532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8532) · [list.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_a4023ab55bfbac26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:25 (enet: enet_list_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-25) · [Адаптер LMX: net.lm2:8532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8532)

- [`net\enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L8553)

  **Форма вызова [`enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L8553):**

  ```lm2
  net\enet\enet_list_move(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [list.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-44)

  Источник: [list.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-27) · [Адаптер LMX: net.lm2:8544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8544) · [list.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_12239a8a449f4f6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:27 (enet: enet_list_move)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-27) · [Адаптер LMX: net.lm2:8544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8544)

- [`net\enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L8358)

  **Форма вызова [`enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L8358):**

  ```lm2
  net\enet\enet_list_remove(input_arg1)
  ```

  **Реализация C:** [list.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-35)

  Источник: [list.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-26) · [Адаптер LMX: net.lm2:8353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8353) · [list.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_a378d1f975619f59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:26 (enet: enet_list_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-26) · [Адаптер LMX: net.lm2:8353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8353)

- [`net\enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L9302)

  **Форма вызова [`enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L9302):**

  ```lm2
  net\enet\enet_list_size(input_arg1)
  ```

  **Реализация C:** [list.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-62)

  Источник: [list.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:9297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9297) · [list.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7c035c48814806b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:29 (enet: enet_list_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:9297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9297)

- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L23063)

  **Результат:** SYS_ARCH_TIMEOUT по timeout, любое другое значение, если сообщение было получено

  **Форма вызова [`sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L23063):**

  ```lm2
  net\lwip\sys_arch_mbox_fetch(input_mbox input_msg input_timeout)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-385) · [port/sys_arch.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-415) · [win32/sys_arch.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-632)

  Источник: [sys.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23053) · [sys.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23053)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_98852c67b43f6429).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L23048)

  **Результат:** 0 (миллисекунды), если сообщение получено, или SYS_MBOX_EMPTY, если почтовый ящик пуст.

  **Форма вызова [`sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L23048):**

  ```lm2
  net\lwip\sys_arch_mbox_tryfetch(input_mbox input_msg)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-418) · [port/sys_arch.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-382) · [win32/sys_arch.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-672)

  Источник: [sys.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23040) · [sys.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-355) · [Адаптер LMX: net.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23040)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_38419793c2274e7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L24713)

  **Форма вызова [`sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L24713):**

  ```lm2
  net\lwip\sys_mbox_free(input_mbox)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-440) · [port/sys_arch.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-285) · [win32/sys_arch.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-548)

  Источник: [sys.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:24709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709) · [sys.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:24709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c2f3868ad2a59d53).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L23007)

  **Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

  **Форма вызова [`sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L23007):**

  ```lm2
  net\lwip\sys_mbox_new(input_mbox input_size)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-321) · [port/sys_arch.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-264) · [win32/sys_arch.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-526)

  Источник: [sys.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22999) · [sys.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22999)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f37375bafa236685).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L23035)

  **Форма вызова [`sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L23035):**

  ```lm2
  net\lwip\sys_mbox_post(input_mbox input_msg)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-336) · [port/sys_arch.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-345) · [win32/sys_arch.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-565)

  Источник: [sys.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:23029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23029) · [sys.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:23029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23029)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a6990bc9af7d707d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24718)

  **Форма вызова [`sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24718):**

  ```lm2
  net\lwip\sys_mbox_set_invalid(input_mbox)
  ```

  Источник: [sys.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:24709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709) · [sys.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-389) · [Адаптер LMX: net.lm2:24709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5afab5e4af7617e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L23019)

  **Форма вызова [`sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L23019):**

  ```lm2
  net\lwip\sys_mbox_trypost(input_mbox input_msg)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-347) · [port/sys_arch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-302) · [win32/sys_arch.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-591)

  Источник: [sys.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:23012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012) · [sys.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:23012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1e72565c69fbb3e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L23025)

  **Форма вызова [`sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L23025):**

  ```lm2
  net\lwip\sys_mbox_trypost_fromisr(input_mbox input_msg)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-364) · [port/sys_arch.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-339) · [win32/sys_arch.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-626)

  Источник: [sys.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:23012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012) · [sys.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:23012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cf19824a7ab09058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L24705)

  **Форма вызова [`sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L24705):**

  ```lm2
  net\lwip\sys_mbox_valid(input_mbox)
  ```

  <a id="worked-capi_0d88fc9c0d0eaf71"></a>
  **Пример на LMX · `sys_mbox_valid`**

  Сверим ответ `sys_mbox_valid` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\lwip\sys_mbox_valid(mbox)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  Источник: [sys.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:24700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24700) · [sys.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-379) · [Адаптер LMX: net.lm2:24700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24700)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0d88fc9c0d0eaf71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_7c035c48814806b1"></a>
#### Пример на LMX · `enet_list_size`

Инициализируем список ENet через `enet_list_clear` и добавим в него три разных узла. Проверим длину очереди.

```lm2
QueuedItems:
    @net\enet\ENetList: queue
    return: size_t
    run:
        return: net\enet\enet_list_size(queue)
```

Функция насчитает 3 узла. Служебный узел границы списка в длину не входит.

[`enet_list_size`](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7c035c48814806b1) · [Исходные данные](../../docs/core_catalog/bindings/systems_enet.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/systems_enet.help.lm2#L61)

**Практические примеры**

- [Дополнить пакет ENet перед отправкой](../../docs/core_catalog/bindings/help/systems_enet.ru.md#scenario-more_systems_enet_packet_resize)

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `newTimeBase`, `msecs`, `handler`, `arg`, `handler_name` | NewTimeBase задаёт часы ENet в миллисекундах. Timeout назначает handler(arg) через msecs миллисекунд; untimeout отменяет ту же пару. Handler_name — диагностическое имя; cyclic_timer получает описание циклического таймера как arg. |
| `s1`, `s2`, `len` | Memcmp_consttime сравнивает len байтов двух участков s1/s2. |

- [`net\enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L9209)

  Возвращает время стены в миллисекундах. Его начальное значение не указано, если не установлено иное.

  **Форма вызова [`enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L9209):**

  ```lm2
  net\enet\enet_time_get()
  ```

  <a id="worked-capi_ba04ff619bdb43b3"></a>
  **Пример на LMX · `enet_time_get`**

  Соберём входные данные для `enet_time_get` в одном описании метода.

  ```lm2
  ReadEnetTimeGet:
      return: net\enet\enet_uint32
      run:
          return: net\enet\enet_time_get()
  ```

  При вызове `run` получим значение типа `enet_uint32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [unix.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-84) · [win32.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-52)

  Источник: [enet.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-486) · [Адаптер LMX: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9198) · [enet.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9198)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_ba04ff619bdb43b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:490 (enet: enet_time_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9198)

- [`net\enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L8507)

  Устанавливает текущее время стены в миллисекундах.

  **Форма вызова [`enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L8507):**

  ```lm2
  net\enet\enet_time_set(input_arg1)
  ```

  **Реализация C — варианты исходников:** [unix.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-94) · [win32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-58)

  Источник: [enet.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:8502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8502) · [enet.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:8502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8502)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_c7933224b6c69530).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:494 (enet: enet_time_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:8502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8502)

- [`net\lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L23811)

  callback таймера, которая вызывает cycl->handler() и перепланирует себя.

  **Форма вызова [`lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L23811):**

  ```lm2
  net\lwip\lwip_cyclic_timer(input_arg)
  ```

  **Реализация C:** [timeouts.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-232)

  Источник: [timeouts.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-223) · [timeouts.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:23806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23806)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_928f37af39f05c8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L19426)

  Это может быть #определено для чего-то, существующего на вашей платформе. Цель этой function — сравнить memory с постоянным временем выполнения, чтобы предотвратить атаки по времени на различные части stack. Для этого, в отличие от memcmp(), она возвращает только: 0: равно!= 0: не равно.

  **Форма вызова [`lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L19426):**

  ```lm2
  net\lwip\lwip_memcmp_consttime(input_s1 input_s2 input_len)
  ```

  **Реализация C:** [def.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-274)

  Источник: [def.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19414) · [def.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19414)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5225f3cc3b280df5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23561)

  **Форма вызова [`sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23561):**

  ```lm2
  net\lwip\sys_check_timeouts()
  ```

  **Реализация C:** [timeouts.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-355)

  Источник: [timeouts.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_25626c6cddee5a1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23759)

  Перебазируйте время timeout на текущее время. Это необходимо, если sys_check_timeouts() не вызывалась в течение длительного времени (например, в целях экономии энергии), чтобы предотвратить вызов всех таймерных function этого периода.

  **Форма вызова [`sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L23759):**

  ```lm2
  net\lwip\sys_restart_timeouts()
  ```

  **Реализация C:** [timeouts.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-409)

  Источник: [timeouts.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-403) · [timeouts.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fd04b7af1384e231).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L23260)

  **Форма вызова [`sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L23260):**

  ```lm2
  net\lwip\sys_timeout(input_msecs input_handler input_arg)
  ```

  **Реализация C:** [timeouts.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-290)

  Источник: [timeouts.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:23252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23252)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3d6ab7288210ac79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L23275)

  **Форма вызова [`sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L23275):**

  ```lm2
  net\lwip\sys_timeout_debug(input_msecs input_handler input_arg input_handler_name)
  ```

  Источник: [timeouts.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:23265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23265)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5e2f5a19580707ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L23502)

  **Форма вызова [`sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L23502):**

  ```lm2
  net\lwip\sys_timeouts_get_next_timeout()
  ```

  **Реализация C:** [timeouts.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-128)

  Источник: [timeouts.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:23497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23497)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3ff98232ccc4863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L23765)

  Инициализируйте этот модуль

  **Форма вызова [`sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L23765):**

  ```lm2
  net\lwip\sys_timeouts_init()
  ```

  **Реализация C:** [timeouts.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-264)

  Источник: [timeouts.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-263) · [timeouts.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e561a089aebeabfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L23567)

  Возвращает время, оставшееся до наступления следующего timeout. Если timeout не поставлены в очередь, возвращается 0xffffffff.

  **Форма вызова [`sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L23567):**

  ```lm2
  net\lwip\sys_timeouts_sleeptime()
  ```

  **Реализация C:** [timeouts.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-431)

  Источник: [timeouts.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-427) · [timeouts.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c1b01f223e6cbe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23174)

  Просмотрите список timeout (только для этой задачи) и удалите первую соответствующую запись (последующие записи остаются нетронутыми), даже если timeout еще не сработал.

  **Форма вызова [`sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23174):**

  ```lm2
  net\lwip\sys_untimeout(input_handler input_arg)
  ```

  **Реализация C:** [timeouts.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-317)

  Источник: [timeouts.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-308) · [timeouts.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:23166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23166)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0441da45e245430f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Порядок байтов

Преобразования переводят целое значение между порядком байтов узла и сетевым представлением.

`x` — Целое слово для преобразования между host и network byte order; htons обрабатывает 16 бит, htonl — 32.

- [`net\lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L25414)

  Преобразуйте u32_t из хостового в сетевой byte order.

  **Результат:** n в сетевом byte order

  **Форма вызова [`lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L25414):**

  ```lm2
  net\lwip\lwip_htonl(input_x)
  ```

  <a id="worked-capi_d95e7e07688ff430"></a>
  **Пример на LMX · `lwip_htonl`**

  Соберём входные данные для `lwip_htonl` в одном описании метода.

  ```lm2
  ReadLwipHtonl:
      net\lwip\u32_t: x
      return: net\lwip\u32_t
      run:
          return: net\lwip\lwip_htonl(x)
  ```

  При вызове `run` получим значение типа `u32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [def.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-90)

  Источник: [def.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-83) · [def.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:25407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25407)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d95e7e07688ff430).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L25372)

  Преобразуйте u16_t из хостового в сетевой byte order.

  **Результат:** n в сетевом byte order

  **Форма вызова [`lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L25372):**

  ```lm2
  net\lwip\lwip_htons(input_x)
  ```

  **Реализация C:** [def.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-76)

  Источник: [def.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-69) · [def.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:25365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25365)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ca767eec311ea079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
