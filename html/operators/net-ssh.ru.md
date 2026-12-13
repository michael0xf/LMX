# Защищённые соединения SSH

Защищённые соединения SSH — библиотека libssh2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\ssh`.

Установите SSH-сеанс, проверьте ключ удалённой стороны и выполните аутентификацию пользователя. Затем открывайте каналы команд или передачи данных; SFTP предоставляет отдельный набор файловых операций поверх сеанса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libssh2 | [Справка](../../docs/core_catalog/bindings/systems_libssh2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L29557) | Подключения SSH2, удалённые команды и передача файлов по SCP и SFTP. |

## Содержание

- [Сеансы и соединения](#purpose-session)
- [Аутентификация и ключи](#purpose-authentication)
- [Каналы и команды](#purpose-channels)
- [Передача файлов](#purpose-files)
- [Настройка, ресурсы и диагностика](#purpose-resources)

<a id="purpose-session"></a>
## Сеансы и соединения

Создайте SSH-сеанс поверх транспорта и выполните handshake перед аутентификацией и открытием каналов.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `banner`, `blocking` | session — настраиваемый сеанс SSH; banner задаёт строку приветствия, blocking выбирает блокирующий режим. |
| `cbtype`, `callback`, `errcode`, `errmsg` | cbtype выбирает назначение callback. Set_last_error записывает в сеанс код errcode и текст errmsg. |
| `want_reply`, `interval`, `timeout` | want_reply требует ответ на keepalive; interval — секунды между проверками. Set_timeout принимает миллисекунды и 0 отключает тайм-аут. Set_read_timeout принимает секунды; значение ≤ 0 выбирает 60 секунд. |

- [`net\ssh\keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L30858)

  libssh2_keepalive_config()

  **Форма вызова [`libssh2_keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L30858):**

  ```lm2
  net\ssh\libssh2\keepalive_config(input_session input_want_reply input_interval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите, как часто следует отправлять сообщения поддержки активности.  WANT_REPLY указывает, должны ли сообщения поддержки активности запрашивать ответ от сервера.  INTERVAL — это количество секунд, которое может пройти без каких-либо операций ввода-вывода. Используйте 0 (по умолчанию), чтобы отключить проверки активности.  Чтобы избежать некоторых угловых случаев цикла занятости, если вы укажете интервал 1, он будет обрабатываться как 2.

  Обратите внимание, что неблокирующие приложения отвечают за отправку сообщений поддержки активности с помощью libssh2_keepalive_send().

  Поддерживающая жизнь штука.

  </details>

  **Реализация C:** [keepalive.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=ru#line-46)

  Источник: [keepalive.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=ru#line-43) · [libssh2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1459) · [Адаптер LMX: net.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30849)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_922b44198dec93cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_keepalive_config](https://libssh2.org/libssh2_keepalive_config.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L30480)

  libssh2_session_banner_set Установите локальный баннер, который будет использоваться при подтверждении связи с сервером.

  **Форма вызова [`libssh2_session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L30480):**

  ```lm2
  net\ssh\libssh2\session_banner_set(input_session input_banner)
  ```

  <a id="worked-capi_d49326b6895bfa61"></a>
  **Пример на LMX · `libssh2_session_banner_set`**

  Сверим ответ `session_banner_set` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\session_banner_set(session banner)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [session.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-390)

  Источник: [session.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-386) · [libssh2.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:30472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30472)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d49326b6895bfa61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_banner_set](https://libssh2.org/libssh2_session_banner_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_callback_set`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_d434939f4decbffd)

  'приведение type': от pointer function к pointer данных

  **Форма вызова `libssh2_session_callback_set`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [session.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-576)

  Источник: [session.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-569) · [libssh2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-660) · [Описание LMX: systems_libssh2.lmx:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-194)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d434939f4decbffd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_callback_set](https://libssh2.org/libssh2_session_callback_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L30844)

  libssh2_session_callback_set2

  **Форма вызова [`libssh2_session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L30844):**

  ```lm2
  net\ssh\libssh2\session_callback_set2(input_session input_cbtype input_callback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить (или сбросить) callback. Возвращает предыдущий адрес.

  </details>

  **Реализация C:** [session.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-492)

  Источник: [session.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-485) · [libssh2.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-656) · [Адаптер LMX: net.lm2:30834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30834)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_41d2708655d39350).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_callback_set2](https://libssh2.org/libssh2_session_callback_set2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30729)

  libssh2_session_set_blocking

  **Фрагмент исходного примера:**

  ```c
      fprintf(stderr, "Could not initialize SSH session.\n");
      goto shutdown;
  }

  /* Since we have set non-blocking, tell libssh2 we are blocking */
  libssh2_session_set_blocking(session, 1);

  /* ... start it up. This will trade welcome banners, exchange keys,
   * and setup crypto, compression, and MAC layers
   */
  rc = libssh2_session_handshake(session, sock);
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30729):**

  ```lm2
  net\ssh\libssh2\session_set_blocking(input_session input_blocking)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включите или выключите режим блокировки канала, аналогично команде socket fcntl(fd, F_SETFL, O_NONBLOCK); type).

  </details>

  **Реализация C:** [session.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1464)

  Источник: [session.c:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1458) · [libssh2.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-988) · [Адаптер LMX: net.lm2:30722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30722)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_dec40dc1cf20fe86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_blocking](https://libssh2.org/libssh2_session_set_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L30768)

  libssh2_session_set_last_error

  **Форма вызова [`libssh2_session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L30768):**

  ```lm2
  net\ssh\libssh2\session_set_last_error(input_session input_errcode input_errmsg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает внутренний error code для сеанса.

  Эта function доступна специально для использования оболочками языка высокого уровня (например, Python или Perl), которые могут расширять возможности библиотеки, по-прежнему полагаясь на ее механизм сообщения об ошибках.

  </details>

  **Реализация C:** [session.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1406)

  Источник: [session.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1397) · [libssh2.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-699) · [Адаптер LMX: net.lm2:30758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30758)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_08db38349e9ff476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_last_error](https://libssh2.org/libssh2_session_set_last_error.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L30884)

  libssh2_session_set_read_timeout

  **Форма вызова [`libssh2_session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L30884):**

  ```lm2
  net\ssh\libssh2\session_set_read_timeout(input_session input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите timeout сеанса (в секундах) при чтении packet или 0, чтобы использовать значение по умолчанию 60 секунд.

  </details>

  **Реализация C:** [session.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1507)

  Источник: [session.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1501) · [libssh2.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-999) · [Адаптер LMX: net.lm2:30877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30877)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_206ddc39c1b4d003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_read_timeout](https://libssh2.org/libssh2_session_set_read_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L30891)

  libssh2_session_set_timeout

  **Форма вызова [`libssh2_session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L30891):**

  ```lm2
  net\ssh\libssh2\session_set_timeout(input_session input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите timeout сеанса (в мсек) для режима блокировки или 0 для отключения timeout.

  </details>

  **Реализация C:** [session.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1486)

  Источник: [session.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1480) · [libssh2.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-995) · [Адаптер LMX: net.lm2:30877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30877)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_3c73ef10426fa31a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_timeout](https://libssh2.org/libssh2_session_set_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session — сеанс SSH; handshake/startup работает на уже подключённом сокете sock. flag/value выбирает и устанавливает свойство сеанса. |
| `reason`, `description`, `lang`, `seconds_to_next` | Отключение передаёт код причины, описание и язык сообщения. Keepalive_send возвращает число секунд до следующей проверки через seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error возвращает текст и его байтовую длину; want_buf выбирает выделенную копию вместо внутреннего указателя. Копию освобождают libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type выбирает категорию алгоритма. prefs задаёт список предпочтений, methods возвращает согласованный алгоритм, supported_algs — массив доступных имён через algs. |

- [`net\ssh\keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L30930)

  libssh2_keepalive_send()

  **Форма вызова [`libssh2_keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L30930):**

  ```lm2
  net\ssh\libssh2\keepalive_send(input_session input_seconds_to_next)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости отправьте сообщение поддержки активности.  SECONDS_TO_NEXT указывает, сколько секунд вы можете спать после этого звонка, прежде чем вам нужно будет позвонить еще раз.  Возвращает 0 в случае успеха или LIBSSH2_ERROR_SOCKET_SEND в случае ошибок ввода-вывода.

  </details>

  **Реализация C:** [keepalive.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=ru#line-58)

  Источник: [libssh2.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1476) · [Адаптер LMX: net.lm2:30922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30922) · [libssh2.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1484) · [Адаптер LMX: net.lm2:30922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30922)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b3e06160e6e38e7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_keepalive_send](https://libssh2.org/libssh2_keepalive_send.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_abstract`](../../docs/core_catalog/bindings/net.lm2#L31562)

  libssh2_session_abstract Получить pointer на абстрактное свойство.

  **Форма вызова [`libssh2_session_abstract`](../../docs/core_catalog/bindings/net.lm2#L31562):**

  ```lm2
  net\ssh\libssh2\session_abstract(input_session)
  ```

  **Реализация C:** [session.c:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1327)

  Источник: [session.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1323) · [libssh2.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-651) · [Адаптер LMX: net.lm2:31556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31556)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_47aa38ff0fa10c0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_abstract](https://libssh2.org/libssh2_session_abstract.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L30799)

  libssh2_session_disconnect_ex

  **Форма вызова [`libssh2_session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L30799):**

  ```lm2
  net\ssh\libssh2\session_disconnect_ex(input_session input_reason input_description input_lang)
  ```

  **Реализация C:** [session.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1244)

  Источник: [session.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1240) · [libssh2.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-674) · [Адаптер LMX: net.lm2:30787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30787)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b2a6c5a7294a0702).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_disconnect_ex](https://libssh2.org/libssh2_session_disconnect_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_flag`](../../docs/core_catalog/bindings/net.lm2#L30829)

  libssh2_session_flag

  **Форма вызова [`libssh2_session_flag`](../../docs/core_catalog/bindings/net.lm2#L30829):**

  ```lm2
  net\ssh\libssh2\session_flag(input_session input_flag input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить/получить flag сеанса

  Вернуть error code.

  </details>

  **Реализация C:** [session.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1421)

  Источник: [session.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1414) · [libssh2.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-704) · [Адаптер LMX: net.lm2:30819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30819)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b1ea56fab3b87cda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_flag](https://libssh2.org/libssh2_session_flag.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_handshake`](../../docs/core_catalog/bindings/net.lm2#L30872)

  libssh2_session_handshake

  **Результат:** 0 в случае успеха или ненулевое значение в случае неудачи.

  **Фрагмент исходного примера:**

  ```c
  libssh2_session_set_blocking(session, 1);

  /* ... start it up. This will trade welcome banners, exchange keys,
   * and setup crypto, compression, and MAC layers
   */
  rc = libssh2_session_handshake(session, sock);
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
      goto shutdown;
  }

  /* At this point we have not yet authenticated.  The first thing to do
   * is check the hostkey's fingerprint against our known hosts Your app
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_handshake`](../../docs/core_catalog/bindings/net.lm2#L30872):**

  ```lm2
  net\ssh\libssh2\session_handshake(input_session input_sock)
  ```

  <a id="worked-capi_0f77e79cdd32c328"></a>
  **Пример на LMX · `libssh2_session_handshake`**

  Проверим, успешно ли завершился вызов `session_handshake`.

  ```lm2
  int: status := net\ssh\libssh2\session_handshake(session sock)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [session.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-874)

  Источник: [session.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-865) · [libssh2.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-672) · [Адаптер LMX: net.lm2:30863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30863)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_0f77e79cdd32c328).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_handshake](https://libssh2.org/libssh2_session_handshake.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L31489)

  libssh2_session_last_errno

  **Фрагмент исходного примера:**

  ```c
  fprintf(stderr, "libssh2_sftp_init().\n");
  do {
      sftp_session = libssh2_sftp_init(session);

      if(!sftp_session) {
          if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
              fprintf(stderr, "non-blocking init\n");
              waitsocket(sock, session); /* now we wait */
          }
          else {
              fprintf(stderr, "Unable to init SFTP session\n");
              goto shutdown;
          }
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L31489):**

  ```lm2
  net\ssh\libssh2\session_last_errno(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает error code

  </details>

  **Реализация C:** [session.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1392)

  Источник: [session.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1387) · [libssh2.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_3ec512da8f82916d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_last_errno](https://libssh2.org/libssh2_session_last_errno.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_last_error`](../../docs/core_catalog/bindings/net.lm2#L30960)

  libssh2_session_last_error

  **Фрагмент исходного примера:**

  ```c

  /* Exec non-blocking on the remote host */
  do {
      channel = libssh2_channel_open_session(session);
      if(channel ||
         libssh2_session_last_error(session, NULL, NULL, 0) !=
         LIBSSH2_ERROR_EAGAIN)
          break;
      waitsocket(sock, session);
  } while(1);
  if(!channel) {
      fprintf(stderr, "Error\n");
      exit(1);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_last_error`](../../docs/core_catalog/bindings/net.lm2#L30960):**

  ```lm2
  net\ssh\libssh2\session_last_error(input_session input_errmsg input_errmsg_len input_want_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает error code и заполняет string ошибки в errmsg. Если want_buf не равно нулю, то string, помещенная в errmsg, должна быть освобождена вызывающей программой. В противном случае предполагается, что он принадлежит libssh2.

  </details>

  **Реализация C:** [session.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1339)

  Источник: [session.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1332) · [libssh2.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-695) · [Адаптер LMX: net.lm2:30948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30948)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_0ce0e800cd9a0091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_last_error](https://libssh2.org/libssh2_session_last_error.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L30782)

  libssh2_session_method_pref Установить предпочтительный method

  **Форма вызова [`libssh2_session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L30782):**

  ```lm2
  net\ssh\libssh2\session_method_pref(input_session input_method_type input_prefs)
  ```

  **Реализация C:** [kex.c:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4192)

  Источник: [kex.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4188) · [libssh2.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-690) · [Адаптер LMX: net.lm2:30772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30772)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_719b0229e833d928).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_method_pref](https://libssh2.org/libssh2_session_method_pref.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_methods`](../../docs/core_catalog/bindings/net.lm2#L30753)

  libssh2_session_methods

  **Форма вызова [`libssh2_session_methods`](../../docs/core_catalog/bindings/net.lm2#L30753):**

  ```lm2
  net\ssh\libssh2\session_methods(input_session input_method_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернуть текущие активные method для method_type.

  примечание: в настоящее время lang_cs и lang_sc всегда имеют пустую string независимо от фактического согласования. string не должны освобождаться.

  </details>

  **Реализация C:** [session.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1264)

  Источник: [session.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1256) · [libssh2.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-693) · [Адаптер LMX: net.lm2:30745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30745)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_acda8a99e838a70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_methods](https://libssh2.org/libssh2_session_methods.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_startup`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_2e7e2cc2bee2615a)

  libssh2_session_startup

  **Результат:** 0 в случае успеха или ненулевое значение в случае неудачи.

  **Форма вызова `libssh2_session_startup`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел. Вместо этого используйте libssh2_session_handshake()! Эта function недостаточно портативна.

  </details>

  **Реализация C:** [session.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-896)

  Источник: [session.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-884) · [libssh2.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-670) · [Описание LMX: systems_libssh2.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-215)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_2e7e2cc2bee2615a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_startup](https://libssh2.org/libssh2_session_startup.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L30814)

  libssh2_session_supported_algs()

  **Форма вызова [`libssh2_session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L30814):**

  ```lm2
  net\ssh\libssh2\session_supported_algs(input_session input_method_type input_algs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполняет алгоритмы списком поддерживаемых акриптографических алгоритмов. Возвращает неотрицательное число (количество поддерживаемых алгоритмов) в случае успеха или отрицательное число (error code) в случае неудачи.

  примечание: в случае успеха алгоритмы должны быть освобождены (путем вызова libssh2_free), когда они больше не нужны.

  libssh2_session_supported_algs возвращает количество возвращенных алгоритмов (положительное число) в случае успеха и отрицательное число в случае неудачи.

  </details>

  **Реализация C:** [kex.c:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4331)

  Источник: [kex.c:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4325) · [libssh2.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-630) · [Адаптер LMX: net.lm2:30804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30804)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_cfa87105ea531c6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_supported_algs](https://libssh2.org/libssh2_session_supported_algs.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`session` — существующий сеанс; запрос возвращает его banner, режим блокировки или тайм-аут. Get_timeout возвращает миллисекунды, get_read_timeout — секунды.

- [`net\ssh\session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L31461)

  libssh2_session_banner_get Получить удаленный баннер (string сервера ID)

  **Форма вызова [`libssh2_session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L31461):**

  ```lm2
  net\ssh\libssh2\session_banner_get(input_session)
  ```

  <a id="worked-capi_6e6338cbe1ee54d4"></a>
  **Пример на LMX · `libssh2_session_banner_get`**

  Сохраним адрес, возвращённый `session_banner_get`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\ssh\libssh2\session_banner_get(session)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [session.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1948)

  Источник: [session.c:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1943) · [libssh2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:31455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31455)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_6e6338cbe1ee54d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_banner_get](https://libssh2.org/libssh2_session_banner_get.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L31483)

  libssh2_session_get_blocking

  **Форма вызова [`libssh2_session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L31483):**

  ```lm2
  net\ssh\libssh2\session_get_blocking(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает режим блокировки сеанса вкл. или выкл.

  </details>

  **Реализация C:** [session.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1474)

  Источник: [session.c:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1469) · [libssh2.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-990) · [Адаптер LMX: net.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a6a231b558cfc21e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_blocking](https://libssh2.org/libssh2_session_get_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31506)

  libssh2_session_get_read_timeout

  **Форма вызова [`libssh2_session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L31506):**

  ```lm2
  net\ssh\libssh2\session_get_read_timeout(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает timeout сеанса. По умолчанию — 60 секунд.

  </details>

  **Реализация C:** [session.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1520)

  Источник: [session.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1515) · [libssh2.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1001) · [Адаптер LMX: net.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4b844768fb82112d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_read_timeout](https://libssh2.org/libssh2_session_get_read_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L31512)

  libssh2_session_get_timeout

  **Форма вызова [`libssh2_session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L31512):**

  ```lm2
  net\ssh\libssh2\session_get_timeout(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает timeout сеанса или 0, если отключено.

  </details>

  **Реализация C:** [session.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1496)

  Источник: [session.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1491) · [libssh2.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-997) · [Адаптер LMX: net.lm2:31500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31500)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_9804452fd85ac2ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_timeout](https://libssh2.org/libssh2_session_get_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Пример на LMX · `libssh2_session_get_blocking`

Для новой сессии libssh2 отключим ожидание ввода-вывода через `libssh2_session_set_blocking` со значением 0. Проверим выбранный режим.

```lm2
IsNonblocking:
    @net\ssh\libssh2\LIBSSH2_SESSION: session
    return: int
    run:
        int: blocking := net\ssh\libssh2\session_get_blocking(session)
        return: blocking = 0
```

Нулевой флаг блокировки означает, что операция может сразу вернуть управление, если данных пока нет.

[`libssh2_session_get_blocking`](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a6a231b558cfc21e) · [Исходные данные](../../docs/core_catalog/bindings/systems_libssh2.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/systems_libssh2.help.lm2#L61)

**Практические примеры**

- [Проверить ключ узла по списку known_hosts](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#scenario-more_systems_ssh_known_host)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`session` — освобождаемый сеанс SSH; освобождение завершает его время жизни после успешного возврата.

- [`net\ssh\session_free`](../../docs/core_catalog/bindings/net.lm2#L31477)

  libssh2_session_free

  **Фрагмент исходного примера:**

  ```c

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
      }

      if(sock != LIBSSH2_INVALID_SOCKET) {
          shutdown(sock, 2);
          LIBSSH2_SOCKET_CLOSE(sock);
      }

  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_free`](../../docs/core_catalog/bindings/net.lm2#L31477):**

  ```lm2
  net\ssh\libssh2\session_free(input_session)
  ```

  <a id="worked-capi_b648ae195fcbd073"></a>
  **Пример на LMX · `libssh2_session_free`**

  Сверим ответ `session_free` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\session_free(session)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает memory, выделенную для сеанса. Также закрывает и освобождает все каналы, подключенные к этому сеансу.

  </details>

  **Реализация C:** [session.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1176)

  Источник: [session.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1169) · [libssh2.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-682) · [Адаптер LMX: net.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b648ae195fcbd073).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_free](https://libssh2.org/libssh2_session_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Создание сеанса SSH

Сеанс хранит состояние обмена с сервером. При создании сеанса можно выбрать, как библиотека будет выделять память. Для этого передайте функции выделения `my_alloc`, освобождения `my_free` и изменения размера блока `my_realloc`. В `abstract` можно указать данные приложения, нужные этим функциям. Нулевые указатели на функции выбирают стандартное управление памятью.

- [`net\ssh\libssh2\session_init_ex`](../../docs/core_catalog/bindings/typed/net.lm2#L75)

  Создаёт сеанс SSH. Можно передать согласованный набор функций выделения, освобождения и изменения размера памяти и их общий контекст.

  **Форма вызова [`session_init_ex`](../../docs/core_catalog/bindings/typed/net.lm2#L75):**

  ```lm2
  net\ssh\libssh2\session_init_ex(input_my_alloc input_my_free input_my_realloc input_abstract)
  ```

  <a id="worked-capi_1db83bfcf9a7d16e"></a>
  **Пример на LMX · `session_init_ex`**

  После инициализации libssh2 создадим сеанс SSH со стандартным распределителем памяти. Для этого передадим три нулевых указателя на функции и пустой контекст.

  ```lm2
  @net\ssh\libssh2\LIBSSH2_SESSION: session := net\ssh\libssh2\session_init_ex(0 0 0 0)
  int: created := session != 0
  ```

  Ненулевой адрес означает, что объект создан. Подключение к серверу выполняется отдельно. По окончании вызовите session_free.

  **Реализация C** [session.c:442 (libssh2_session_init_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1db83bfcf9a7d16e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_init_ex](https://libssh2.org/libssh2_session_init_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-authentication"></a>
## Аутентификация и ключи

Выбранный способ аутентификации связывает пользователя с паролем, ключом или ответами на запросы сервера.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `agent`, `channel`, `pkey`, `hosts` | Сеанс, подключение к агенту, канал, подсистема управления ключами и набор известных узлов выбирают объект операции. |
| `identity`, `username`, `username_len`, `password`, `password_len`, `passphrase`, `hostname`, `hostname_len`, `local_username`, `local_username_len` | identity выбирает ключ агента. Имена пользователей/узла и пароль передаются с байтовыми длинами, когда они предусмотрены; passphrase открывает зашифрованный закрытый ключ. |
| `publickey`, `privatekey`, `publickeyfiledata`, `publickeyfiledata_len`, `privatekeyfiledata`, `privatekeyfiledata_len`, `pubkeydata`, `pubkeydata_len`, `privatekeydata`, `privatekeydata_len` | В fromfile publickey/privatekey — пути файлов. В frommemory и вариантах с pubkeydata/privatekeydata передаются сами байты ключей с отдельными длинами. |
| `passwd_change_cb`, `response_callback`, `sign_callback`, `abstract` | Обработчики обслуживают смену пароля, ответы keyboard-interactive и подпись; abstract связывает пользовательские данные с обработчиком подписи. |
| `data`, `d_len`, `method`, `method_len`, `sig`, `s_len`, `hash_type` | Agent_sign подписывает d_len байтов data выбранным method и возвращает выделенную подпись через sig и её длину через s_len. hash_type выбирает хеш ключа сервера. |
| `host`, `port`, `salt`, `key`, `keylen`, `typemask`, `store`, `knownhost`, `entry` | Узел/порт и ключ заданной длины выбирают проверяемую запись. typemask задаёт формат имени и ключа, salt используется для хешированного имени. Add/check возвращает запись через store/knownhost; del получает entry. |
| `filename`, `line`, `len`, `type`, `known`, `buffer`, `buflen`, `outlen`, `comment`, `commentlen` | Readfile/writeline читает или пишет записи формата type; line/comment имеют байтовые длины. Writeline форматирует known в buffer ёмкостью buflen и сообщает outlen. У session_hostkey len/type — выходы длины и типа ключа. |
| `name`, `name_len`, `blob`, `blob_len`, `attrs`, `num_attrs`, `overwrite`, `num_keys`, `pkey_list`, `banner` | Управление открытыми ключами получает имя, двоичные данные и num_attrs атрибутов; overwrite разрешает замену. List_fetch возвращает num_keys записей через pkey_list. Userauth_banner возвращает приветствие через banner. |

- [`net\ssh\agent_connect`](../../docs/core_catalog/bindings/net.lm2#L31333)

  libssh2_agent_connect()

  **Форма вызова [`libssh2_agent_connect`](../../docs/core_catalog/bindings/net.lm2#L31333):**

  ```lm2
  net\ssh\libssh2\agent_connect(input_agent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подключитесь к ssh-агенту.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  libssh2_agent_connect

  Подключитесь к ssh-агенту.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [agent.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-816)

  Источник: [agent.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-808) · [libssh2.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1355) · [Адаптер LMX: net.lm2:31327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31327)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f4a34fad7704030c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_connect](https://libssh2.org/libssh2_agent_connect.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L31339)

  libssh2_agent_disconnect()

  **Форма вызова [`libssh2_agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L31339):**

  ```lm2
  net\ssh\libssh2\agent_disconnect(input_agent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закройте соединение с ssh-агентом.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  libssh2_agent_disconnect

  Закройте соединение с ssh-агентом.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [agent.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-970)

  Источник: [agent.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-962) · [libssh2.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1421) · [Адаптер LMX: net.lm2:31327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31327)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1ecb223bb7401e6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_disconnect](https://libssh2.org/libssh2_agent_disconnect.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L31345)

  libssh2_agent_list_identities()

  **Форма вызова [`libssh2_agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L31345):**

  ```lm2
  net\ssh\libssh2\agent_list_identities(input_agent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запросите ssh-агент для получения списка идентификаторов.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  libssh2_agent_list_identities

  Запросите ssh-агента для получения списка идентификаторов.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [agent.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-836)

  Источник: [agent.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-828) · [libssh2.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1365) · [Адаптер LMX: net.lm2:31327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31327)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_3b175b5881bd333f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_list_identities](https://libssh2.org/libssh2_agent_list_identities.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_sign`](../../docs/core_catalog/bindings/net.lm2#L29913)

  libssh2_agent_sign()

  **Форма вызова [`libssh2_agent_sign`](../../docs/core_catalog/bindings/net.lm2#L29913):**

  ```lm2
  net\ssh\libssh2\agent_sign(input_agent input_identity input_sig input_s_len input_data input_d_len input_method input_method_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подпишите payload с помощью установленного в системе ssh-агента.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  libssh2_agent_sign

  Подпишите payload с помощью установленного в системе ssh-агента.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [agent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-919)

  Источник: [agent.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-911) · [libssh2.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1404) · [Адаптер LMX: net.lm2:29893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29893)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c14b67e02db40f2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_sign](https://libssh2.org/libssh2_agent_sign.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L29872)

  libssh2_agent_userauth()

  **Форма вызова [`libssh2_agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L29872):**

  ```lm2
  net\ssh\libssh2\agent_userauth(input_agent input_username input_identity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  libssh2_agent_userauth

  Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [agent.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-889)

  Источник: [agent.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-881) · [libssh2.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1392) · [Адаптер LMX: net.lm2:29862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29862)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_cef5e4bd797a009c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_userauth](https://libssh2.org/libssh2_agent_userauth.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L31389)

  libssh2_channel_request_auth_agent

  **Форма вызова [`libssh2_channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L31389):**

  ```lm2
  net\ssh\libssh2\channel_request_auth_agent(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запрашивает, чтобы для сеанса была включена переадресация агента. Запрос должен быть отправлен по определенному каналу, который запускает прослушиватель агента на удаленной стороне. После закрытия канала прослушиватель агента продолжает существовать.

  </details>

  **Реализация C:** [channel.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1222)

  Источник: [channel.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1213) · [libssh2.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-883) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1a92a97867dee381).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_auth_agent](https://libssh2.org/libssh2_channel_request_auth_agent.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L30741)

  libssh2_hostkey_hash

  **Фрагмент исходного примера:**

  ```c
  /* At this point we have not yet authenticated.  The first thing to do
   * is check the hostkey's fingerprint against our known hosts Your app
   * may have it hard coded, may go to a file, may present it to the
   * user, that's your call
   */
  fingerprint = libssh2_hostkey_hash(session, LIBSSH2_HOSTKEY_HASH_SHA1);
  fprintf(stderr, "Fingerprint: ");
  for(i = 0; i < 20; i++) {
      fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
  }
  fprintf(stderr, "\n");

  /* check what authentication methods are available */
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L30741):**

  ```lm2
  net\ssh\libssh2\hostkey_hash(input_session input_hash_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает хэш-подпись. Возвращенный buffer не должен освобождаться. Длина buffer определяется type хеша, т. е. MD5 == 16, SHA1 == 20, SHA256 == 32.

  </details>

  **Реализация C:** [hostkey.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1392)

  Источник: [hostkey.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1383) · [libssh2.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-684) · [Адаптер LMX: net.lm2:30733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30733)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b29d195275c1b6a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_hostkey_hash](https://libssh2.org/libssh2_hostkey_hash.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L30230)

  libssh2_knownhost_add

  **Форма вызова [`libssh2_knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L30230):**

  ```lm2
  net\ssh\libssh2\knownhost_add(input_hosts input_host input_salt input_key input_keylen input_typemask input_store)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

  argument 'type' указывает format данного хоста и ключей:

  plain — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) в кодировке base64!
  custom — другой hash

  Если в качестве type выбран 'sha1', salt должен быть указан в argument salt. Это тоже в кодировке base64.

  SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.  Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

  parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

  </details>

  **Реализация C:** [knownhost.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-284)

  Источник: [knownhost.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-261) · [libssh2.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1158) · [Адаптер LMX: net.lm2:30212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30212)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_25c6910a61a3edcb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_add](https://libssh2.org/libssh2_knownhost_add.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L30207)

  libssh2_knownhost_addc()

  **Форма вызова [`libssh2_knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L30207):**

  ```lm2
  net\ssh\libssh2\knownhost_addc(input_hosts input_host input_salt input_key input_keylen input_comment input_commentlen input_typemask input_store)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

  Принимает argument комментария, который может быть NULL.  Комментарий NULL указывает на отсутствие комментария и запись заканчивается сразу после ключа при записи в файл.  Пустая string комментария "" будет обозначать пустой комментарий, который приведет к написанию одного пробела после ключа.

  argument 'type' указывает format данного хоста и ключей:

  обычный — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) base64 в кодировке!
  кастом - другой хэш

  Если в качестве type выбран 'sha1', соль должна быть указана в argument соли. Это тоже в кодировке base64.

  SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.
  Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

  parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

  libssh2_knownhost_addc

  Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

  Принимает argument комментария, который может быть NULL.  Комментарий NULL указывает на отсутствие комментария и запись заканчивается сразу после ключа при записи в файл.  Пустая string комментария "" будет обозначать пустой комментарий, который приведет к написанию одного пробела после ключа.

  argument 'type' указывает format данного хоста и ключей:

  обычный — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) base64 в кодировке!
  кастом - другой хеш

  Если в качестве type выбран 'sha1', соль должна быть указана в argument соли. Это тоже в кодировке base64.

  SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.  Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

  parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

  </details>

  **Реализация C:** [knownhost.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-322)

  Источник: [knownhost.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-294) · [libssh2.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1164) · [Адаптер LMX: net.lm2:30185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b36be01363a6c0ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_addc](https://libssh2.org/libssh2_knownhost_addc.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L30254)

  libssh2_knownhost_check()

  **Результат:** Значения LIBSSH2_KNOWNHOST_CHECK_* см. ниже.

  LIBSSH2_KNOWNHOST_CHECK_FAILURE
  LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
  LIBSSH2_KNOWNHOST_CHECK_MATCH
  LIBSSH2_KNOWNHOST_CHECK_MISMATCH

  **Форма вызова [`libssh2_knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L30254):**

  ```lm2
  net\ssh\libssh2\knownhost_check(input_hosts input_host input_key input_keylen input_typemask input_knownhost)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте хост и связанный с ним ключ по коллекции известных хостов.

  type — это type/format данного имени хоста.

  plain — ascii "hostname.domain.tld"
  custom — предварительно хешированный в кодировке base64. Обратите внимание, что при этом нельзя использовать соли.

  'knownhost' можно установить на NULL, если эта информация вас не волнует.

  libssh2_knownhost_check

  Проверьте хост и связанный с ним ключ по коллекции известных хостов.

  Маска type — это type/format данного имени хоста и ключа.

  plain — ascii "hostname.domain.tld"
  sha1 — НЕ ПОДДЕРЖИВАЕТСЯ НА ВХОДЕ
  custom — предварительно хешированная кодировка base64. Обратите внимание, что при этом нельзя использовать соли.

  </details>

  **Реализация C:** [knownhost.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-518)

  Источник: [knownhost.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-499) · [libssh2.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1199) · [Адаптер LMX: net.lm2:30235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_7dabfdfc1ca7606c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_check](https://libssh2.org/libssh2_knownhost_check.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L30304)

  эта function идентична приведенной выше, но также принимает argument порта, который позволяет libssh2 лучше проверять

  **Результат:** LIBSSH2_KNOWNHOST_CHECK_FAILURE
  LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
  LIBSSH2_KNOWNHOST_CHECK_MATCH
  LIBSSH2_KNOWNHOST_CHECK_MISMATCH

  **Фрагмент исходного примера:**

  ```c
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
                                           LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                           LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                           &host);

      fprintf(stderr, "Host check: %d, key: %s\n", check,
              (check <= LIBSSH2_KNOWNHOST_CHECK_MISMATCH) ?
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L30304):**

  ```lm2
  net\ssh\libssh2\knownhost_checkp(input_hosts input_host input_port input_key input_keylen input_typemask input_knownhost)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_knownhost_checkp

  Проверьте хост+порт и связанный с ним ключ по набору известных хостов.

  Обратите внимание: если для 'port' указано значение больше нуля, function проверки сможет проверять выделенный ключ для этой конкретной комбинации хост+порт, а если 'port' имеет отрицательное значение, она проверяет только общий ключ хоста.

  Маска type — это type/format данного имени хоста и ключа.

  plain — ascii "hostname.domain.tld"
  sha1 — НЕ ПОДДЕРЖИВАЕТСЯ НА ВХОДЕ
  custom — предварительно хешированный в кодировке base64. Обратите внимание, что при этом нельзя использовать соли.

  </details>

  **Реализация C:** [knownhost.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-551)

  Источник: [knownhost.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-527) · [libssh2.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:30282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30282)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4bf9e2b984771692).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_checkp](https://libssh2.org/libssh2_knownhost_checkp.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L30352)

  libssh2_knownhost_del()

  **Форма вызова [`libssh2_knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L30352):**

  ```lm2
  net\ssh\libssh2\knownhost_del(input_hosts input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить хост из коллекции известных хостов. Структура 'entry' извлекается путем вызова libssh2_knownhost_check().

  libssh2_knownhost_del

  Remove хоста из коллекции известных хостов.

  </details>

  **Реализация C:** [knownhost.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-569)

  Источник: [knownhost.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-562) · [libssh2.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1238) · [Адаптер LMX: net.lm2:30343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30343)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_2bfbf83ba1fdf475).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_del](https://libssh2.org/libssh2_knownhost_del.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L30269)

  libssh2_knownhost_readfile()

  **Фрагмент исходного примера:**

  ```c
      /* eeek, do cleanup here */
      return 2;
  }

  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
                             LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L30269):**

  ```lm2
  net\ssh\libssh2\knownhost_readfile(input_hosts input_filename input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте пары хостов+ключей из данного файла.

  Возвращает отрицательное значение для ошибки или количества успешно добавленных хостов.

  В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

  libssh2_knownhost_readfile

  Чтение пар хост+ключ из заданного файла.

  Возвращает отрицательное значение для ошибки или количества успешно добавленных хостов.

  </details>

  **Реализация C:** [knownhost.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-960)

  Источник: [knownhost.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-950) · [libssh2.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1270) · [Адаптер LMX: net.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30259)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_fb03d0be8dc139a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_readfile](https://libssh2.org/libssh2_knownhost_readfile.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L30321)

  libssh2_knownhost_readline()

  **Форма вызова [`libssh2_knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L30321):**

  ```lm2
  net\ssh\libssh2\knownhost_readline(input_hosts input_line input_len input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передать строку файла с 'type'. Это заставляет libssh2 прочитать эту строку.

  Поддерживается только type LIBSSH2_KNOWNHOST_FILE_OPENSSH.

  libssh2_knownhost_readline

  Передать строку файла с 'type'.

  Поддерживается только type LIBSSH2_KNOWNHOST_FILE_OPENSSH.

  Format строки OpenSSH:

  <host> <key>

  Две части формируются следующим образом:

  <host> может быть
  <name> или <hash>

  <name> состоит из
  [name], после которого необязательно следует [,name] один или несколько раз

  <hash> состоит из
  |1|<salt>|hash

  <key> может быть одним из следующих:
  [bit RSA] [e] [n как десятичное число] 'ssh-dss' [ключ в кодировке Base64] 'ssh-rsa' [ключ в кодировке Base64]

  </details>

  **Реализация C:** [knownhost.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-879)

  Источник: [knownhost.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-850) · [libssh2.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1258) · [Адаптер LMX: net.lm2:30309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30309)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_3d2af56b34609659).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_readline](https://libssh2.org/libssh2_knownhost_readline.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L30277)

  libssh2_knownhost_writefile()

  **Фрагмент исходного примера:**

  ```c
  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
                             LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L30277):**

  ```lm2
  net\ssh\libssh2\knownhost_writefile(input_hosts input_filename input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите пары хост+ключ в данный файл.

  В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

  libssh2_knownhost_writefile

  Запишите пары хост+ключ в данный файл.

  </details>

  **Реализация C:** [knownhost.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1200)

  Источник: [knownhost.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1194) · [libssh2.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1306) · [Адаптер LMX: net.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30259)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_2c138bfd0cd9a675).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_writefile](https://libssh2.org/libssh2_knownhost_writefile.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L30374)

  libssh2_knownhost_writeline()

  **Форма вызова [`libssh2_knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L30374):**

  ```lm2
  net\ssh\libssh2\knownhost_writeline(input_hosts input_known input_buffer input_buflen input_outlen input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попросите libssh2 преобразовать известный хост в выходную строку для хранения.

  Обратите внимание, что эта function возвращает LIBSSH2_ERROR_BUFFER_TOO_SMALL, если данный output buffer слишком мал для хранения желаемого вывода.

  В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

  </details>

  **Реализация C:** [knownhost.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1177)

  Источник: [libssh2.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30357) · [libssh2.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1300) · [Адаптер LMX: net.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30357)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_959f615e4685c70b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_writeline](https://libssh2.org/libssh2_knownhost_writeline.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L30417)

  libssh2_publickey_add_ex

  **Форма вызова [`libssh2_publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L30417):**

  ```lm2
  net\ssh\libssh2\publickey_add_ex(input_pkey input_name input_name_len input_blob input_blob_len input_overwrite input_num_attrs input_attrs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавить новую запись public key

  </details>

  **Реализация C:** [publickey.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-589)

  Источник: [publickey.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-583) · [libssh2_publickey.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:30395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30395)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c8fc0a4d736106dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_add_ex](https://libssh2.org/libssh2_publickey_add_ex.html) · [Исходник C: libssh2_publickey.h:90 (libssh2: libssh2_publickey_add_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:30395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30395)

- [`net\ssh\publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L30467)

  libssh2_publickey_list_fetch Получить список поддерживаемых public key с сервера.

  **Форма вызова [`libssh2_publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L30467):**

  ```lm2
  net\ssh\libssh2\publickey_list_fetch(input_pkey input_num_keys input_pkey_list)
  ```

  **Реализация C:** [publickey.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-822)

  Источник: [publickey.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-818) · [libssh2_publickey.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:30456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30456)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b5dba35622047202).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_list_fetch](https://libssh2.org/libssh2_publickey_list_fetch.html) · [Исходник C: libssh2_publickey.h:115 (libssh2: libssh2_publickey_list_fetch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:30456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30456)

- [`net\ssh\publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L30438)

  libssh2_publickey_remove_ex Удалите существующий открытый ключ, чтобы с его помощью больше нельзя было выполнять аутентификацию.

  **Форма вызова [`libssh2_publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L30438):**

  ```lm2
  net\ssh\libssh2\publickey_remove_ex(input_pkey input_name input_name_len input_blob input_blob_len)
  ```

  **Реализация C:** [publickey.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-737)

  Источник: [publickey.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-732) · [libssh2_publickey.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:30422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30422)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_787cf16e0a8d3973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_remove_ex](https://libssh2.org/libssh2_publickey_remove_ex.html) · [Исходник C: libssh2_publickey.h:104 (libssh2: libssh2_publickey_remove_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:30422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30422)

- [`net\ssh\session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L31014)

  libssh2_session_hostkey

  **Фрагмент исходного примера:**

  ```c

  /* store all known hosts to here */
  libssh2_knownhost_writefile(nh, "dumpfile",
                              LIBSSH2_KNOWNHOST_FILE_OPENSSH);

  fingerprint = libssh2_session_hostkey(session, &len, &type);
  if(fingerprint) {
      struct libssh2_knownhost *host;
      int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                           fingerprint, len,
                                           LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                           LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                           &host);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L31014):**

  ```lm2
  net\ssh\libssh2\session_hostkey(input_session input_len input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает ключ и длину сервера.

  </details>

  **Реализация C:** [hostkey.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1479)

  Источник: [hostkey.c:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1472) · [libssh2.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-687) · [Адаптер LMX: net.lm2:31004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31004)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1ca62bf4663872fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_hostkey](https://libssh2.org/libssh2_session_hostkey.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L31496)

  libssh2_userauth_authenticated

  **Результат:** 0, если еще не аутентифицирован 1, если аутентифицирован уже

  **Форма вызова [`libssh2_userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L31496):**

  ```lm2
  net\ssh\libssh2\userauth_authenticated(input_session)
  ```

  <a id="worked-capi_dcbe8b7dab6343f5"></a>
  **Пример на LMX · `libssh2_userauth_authenticated`**

  Сверим ответ `userauth_authenticated` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\userauth_authenticated(session)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [userauth.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-278)

  Источник: [userauth.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-271) · [libssh2.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-714) · [Адаптер LMX: net.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_dcbe8b7dab6343f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_authenticated](https://libssh2.org/libssh2_userauth_authenticated.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L30943)

  libssh2_userauth_banner

  **Форма вызова [`libssh2_userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L30943):**

  ```lm2
  net\ssh\libssh2\userauth_banner(input_session input_banner)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить баннерное сообщение с сервера, если оно доступно.
  Если такое сообщение не отправлено сервером или попытка аутентификации не была предпринята, эта function возвращает LIBSSH2_ERROR_MISSING_AUTH_BANNER.

  </details>

  **Реализация C:** [userauth.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-254)

  Источник: [userauth.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-247) · [libssh2.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-712) · [Адаптер LMX: net.lm2:30935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30935)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_2f63f6fe3c1e96a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_banner](https://libssh2.org/libssh2_userauth_banner.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30682)

  libssh2_userauth_hostbased_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

  **Форма вызова [`libssh2_userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30682):**

  ```lm2
  net\ssh\libssh2\userauth_hostbased_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase input_hostname input_hostname_len input_local_username input_local_username_len)
  ```

  **Реализация C:** [userauth.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-1239)

  Источник: [userauth.c:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-1235) · [libssh2.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-756) · [Адаптер LMX: net.lm2:30658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30658)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_7f2103dcb411aac4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_hostbased_fromfile_ex](https://libssh2.org/libssh2_userauth_hostbased_fromfile_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_5c25bd71c5fa0b69)

  response_callback снабжен заполненным array подсказок библиотеки, но клиент должен выделить и заполнить отдельные ответы. array ответов уже выделен. Данные ответов будут освобождены libssh2 после возврата callback, но до последующего вызова callback.

  **Форма вызова `libssh2_userauth_keyboard_interactive_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_userauth_keyboard_interactive_ex

  Аутентификация с использованием аутентификации «запрос-ответ».

  </details>

  **Реализация C:** [userauth.c:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2374)

  Источник: [userauth.c:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2368) · [libssh2.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-788) · [Описание LMX: systems_libssh2.lmx:271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_5c25bd71c5fa0b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_keyboard_interactive_ex](https://libssh2.org/libssh2_userauth_keyboard_interactive_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_list`](../../docs/core_catalog/bindings/net.lm2#L30632)

  Пользовательская аутентификация API

  **Фрагмент исходного примера:**

  ```c
      fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
  }
  fprintf(stderr, "\n");

  /* check what authentication methods are available */
  userauthlist = libssh2_userauth_list(session, username,
                                       (unsigned int)strlen(username));
  if(userauthlist) {
      fprintf(stderr, "Authentication methods: %s\n", userauthlist);
      if(strstr(userauthlist, "password")) {
          auth_pw |= 1;
      }
      if(strstr(userauthlist, "keyboard-interactive")) {
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_userauth_list`](../../docs/core_catalog/bindings/net.lm2#L30632):**

  ```lm2
  net\ssh\libssh2\userauth_list(input_session input_username input_username_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_userauth_list

  Список method аутентификации приведет к успешному входу в систему, если "none" разрешен для этого пользователя. Не является общей конфигурацией для любого сервера SSH, хотя имя пользователя должно быть NULL или string с нулевым завершением.

  </details>

  **Реализация C:** [userauth.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-238)

  Источник: [userauth.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-230) · [libssh2.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-708) · [Адаптер LMX: net.lm2:30622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30622)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_39c7acb5656ff490).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_list](https://libssh2.org/libssh2_userauth_list.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_password_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6d47999b1b28d253)

  libssh2_userauth_password_ex

  **Форма вызова `libssh2_userauth_password_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Старый простой вход

  </details>

  **Реализация C:** [userauth.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-548)

  Источник: [userauth.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-541) · [libssh2.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-717) · [Описание LMX: systems_libssh2.lmx:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_6d47999b1b28d253).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_password_ex](https://libssh2.org/libssh2_userauth_password_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_80c74a563918c3b1)

  libssh2_userauth_publickey_ex Аутентификация с использованием внешней callback.

  **Форма вызова `libssh2_userauth_publickey`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  **Реализация C:** [userauth.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2072)

  Источник: [userauth.c:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2068) · [libssh2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-747) · [Описание LMX: systems_libssh2.lmx:275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-275)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_80c74a563918c3b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey](https://libssh2.org/libssh2_userauth_publickey.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30653)

  libssh2_userauth_publickey_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

  **Форма вызова [`libssh2_userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L30653):**

  ```lm2
  net\ssh\libssh2\userauth_publickey_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase)
  ```

  **Реализация C:** [userauth.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2047)

  Источник: [userauth.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2043) · [libssh2.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-732) · [Адаптер LMX: net.lm2:30637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30637)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4c6e8a25c016e258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_fromfile_ex](https://libssh2.org/libssh2_userauth_publickey_fromfile_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L30617)

  libssh2_userauth_publickey_frommemory Аутентификация с использованием пары ключей из memory.

  **Форма вызова [`libssh2_userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L30617):**

  ```lm2
  net\ssh\libssh2\userauth_publickey_frommemory(input_session input_username input_username_len input_publickeyfiledata input_publickeyfiledata_len input_privatekeyfiledata input_privatekeyfiledata_len input_passphrase)
  ```

  **Реализация C:** [userauth.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2017)

  Источник: [userauth.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2013) · [libssh2.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-779) · [Адаптер LMX: net.lm2:30597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30597)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_53d7382f4479ca49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_frommemory](https://libssh2.org/libssh2_userauth_publickey_frommemory.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\userauth_publickey_sk`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_440751f915e4f005)

  libssh2_userauth_publickey_sk

  **Форма вызова `libssh2_userauth_publickey_sk`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аутентификация с использованием внешней callback

  </details>

  **Реализация C:** [userauth.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2393)

  Источник: [userauth.c:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2387) · [libssh2.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-808) · [Описание LMX: systems_libssh2.lmx:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_440751f915e4f005).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_sk](https://libssh2.org/libssh2_userauth_publickey_sk.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента либо набор известных узлов, освобождаемый соответствующей free-функцией. |
| `pkey`, `pkey_list` | List_free освобождает список pkey_list, полученный у подсистемы pkey; shutdown завершает саму подсистему. |

- [`net\ssh\agent_free`](../../docs/core_catalog/bindings/net.lm2#L31354)

  libssh2_agent_free()

  **Форма вызова [`libssh2_agent_free`](../../docs/core_catalog/bindings/net.lm2#L31354):**

  ```lm2
  net\ssh\libssh2\agent_free(input_agent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

  libssh2_agent_free

  Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

  </details>

  **Реализация C:** [agent.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-984)

  Источник: [agent.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-977) · [libssh2.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:31349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31349)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a612651f2d8bd1a7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_free](https://libssh2.org/libssh2_agent_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L31417)

  libssh2_knownhost_free()

  **Фрагмент исходного примера:**

  ```c
  }
  else {
      /* eeek, do cleanup here */
      return 3;
  }
  libssh2_knownhost_free(nh);

  if(strlen(password) != 0) {
      /* We could authenticate via password */
      while((rc = libssh2_userauth_password(session, username, password)) ==
            LIBSSH2_ERROR_EAGAIN);
      if(rc) {
          fprintf(stderr, "Authentication by password failed.\n");
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L31417):**

  ```lm2
  net\ssh\libssh2\knownhost_free(input_hosts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Бесплатная целая коллекция известных хостов.

  libssh2_knownhost_free

  Бесплатная целая коллекция известных хостов.

  </details>

  **Реализация C:** [knownhost.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-602)

  Источник: [knownhost.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-595) · [libssh2.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1249) · [Адаптер LMX: net.lm2:31412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31412)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_16a9392296e547b5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_free](https://libssh2.org/libssh2_knownhost_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L30451)

  libssh2_publickey_list_free Освободить ранее полученный список public key.

  **Форма вызова [`libssh2_publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L30451):**

  ```lm2
  net\ssh\libssh2\publickey_list_free(input_pkey input_pkey_list)
  ```

  **Реализация C:** [publickey.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1222)

  Источник: [publickey.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1218) · [libssh2_publickey.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:30443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30443)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_12c83ff6bd789d63).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_list_free](https://libssh2.org/libssh2_publickey_list_free.html) · [Исходник C: libssh2_publickey.h:119 (libssh2: libssh2_publickey_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:30443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30443)

- [`net\ssh\publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31450)

  libssh2_publickey_shutdown Завершите работу подсистемы открытых ключей.

  **Форма вызова [`libssh2_publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31450):**

  ```lm2
  net\ssh\libssh2\publickey_shutdown(input_pkey)
  ```

  <a id="worked-capi_4a312f4dbe0b3300"></a>
  **Пример на LMX · `libssh2_publickey_shutdown`**

  Сверим ответ `publickey_shutdown` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\publickey_shutdown(pkey)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [publickey.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1248)

  Источник: [publickey.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1244) · [libssh2_publickey.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:31443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31443)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4a312f4dbe0b3300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_shutdown](https://libssh2.org/libssh2_publickey_shutdown.html) · [Исходник C: libssh2_publickey.h:122 (libssh2: libssh2_publickey_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:31443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31443)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента или набор известных узлов, записи которого обходятся; get_identity_path возвращает путь сокета агента. |
| `prev`, `store` | prev — предыдущая запись, NULL начинает обход; store получает следующую запись. |

- [`net\ssh\agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L29888)

  libssh2_agent_get_identity()

  **Результат:** 0, если точный public key был сохранен в 'store'
  1 , если конец public key [отрицательный] при ошибках

  **Форма вызова [`libssh2_agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L29888):**

  ```lm2
  net\ssh\libssh2\agent_get_identity(input_agent input_store input_prev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

  libssh2_agent_get_identity

  Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

  </details>

  **Реализация C:** [agent.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-857)

  Источник: [agent.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-844) · [libssh2.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:29877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29877)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c8fb2fa8cd8e04e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_get_identity](https://libssh2.org/libssh2_agent_get_identity.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L31323)

  libssh2_agent_get_identity_path()

  **Форма вызова [`libssh2_agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L31323):**

  ```lm2
  net\ssh\libssh2\agent_get_identity_path(input_agent)
  ```

  <a id="worked-capi_6278d81e00628fa5"></a>
  **Пример на LMX · `libssh2_agent_get_identity_path`**

  Сохраним адрес, возвращённый `agent_get_identity_path`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\ssh\libssh2\agent_get_identity_path(agent)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает путь к socket пользовательского идентификатора агента, если он установлен.

  libssh2_agent_get_identity_path

  Возвращает путь к пользовательскому socket агента, если он установлен

  </details>

  **Реализация C:** [agent.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-1029)

  Источник: [agent.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-1023) · [libssh2.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1450) · [Адаптер LMX: net.lm2:31317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31317)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_6278d81e00628fa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_get_identity_path](https://libssh2.org/libssh2_agent_get_identity_path.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L30338)

  libssh2_knownhost_get()

  **Результат:** 0, если в 'store'
  1  был сохранен точный хост, если конец хостов [отрицательный] при ошибках

  **Форма вызова [`libssh2_knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L30338):**

  ```lm2
  net\ssh\libssh2\knownhost_get(input_hosts input_store input_prev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

  libssh2_knownhost_get

  Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый.

  </details>

  **Реализация C:** [knownhost.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1257)

  Источник: [knownhost.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1245) · [libssh2.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1319) · [Адаптер LMX: net.lm2:30326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30326)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_df235e6d19d02f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_get](https://libssh2.org/libssh2_knownhost_get.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — сеанс, к которому привязывается новый объект агента, набора известных узлов или подсистемы открытых ключей.

- [`net\ssh\agent_init`](../../docs/core_catalog/bindings/net.lm2#L31522)

  libssh2_agent_init()

  **Форма вызова [`libssh2_agent_init`](../../docs/core_catalog/bindings/net.lm2#L31522):**

  ```lm2
  net\ssh\libssh2\agent_init(input_session)
  ```

  <a id="worked-capi_227f387c01fc0796"></a>
  **Пример на LMX · `libssh2_agent_init`**

  Сохраним адрес, возвращённый `agent_init`, и проверим его перед обращением к данным.

  ```lm2
  @net\ssh\libssh2\LIBSSH2_AGENT: address := net\ssh\libssh2\agent_init(session)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте handle ssh-агента. Возвращает pointer на handle.

  libssh2_agent_init

  Инициализируйте handle ssh-агента. Возвращает pointer на handle.

  </details>

  **Реализация C:** [agent.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-784)

  Источник: [agent.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-777) · [libssh2.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1346) · [Адаптер LMX: net.lm2:31516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31516)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_227f387c01fc0796).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_init](https://libssh2.org/libssh2_agent_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L31532)

  libssh2_knownhost_init()

  **Фрагмент исходного примера:**

  ```c
  if(rc) {
      fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
      goto shutdown;
  }

  nh = libssh2_knownhost_init(session);
  if(!nh) {
      /* eeek, do cleanup here */
      return 2;
  }

  /* read all hosts from here */
  libssh2_knownhost_readfile(nh, "known_hosts",
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L31532):**

  ```lm2
  net\ssh\libssh2\knownhost_init(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

  libssh2_knownhost_init

  Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

  </details>

  **Реализация C:** [knownhost.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-94)

  Источник: [knownhost.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-87) · [libssh2.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1103) · [Адаптер LMX: net.lm2:31526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31526)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_6c838e22d303555a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_init](https://libssh2.org/libssh2_knownhost_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\publickey_init`](../../docs/core_catalog/bindings/net.lm2#L31542)

  Подсистема открытых ключей

  **Форма вызова [`libssh2_publickey_init`](../../docs/core_catalog/bindings/net.lm2#L31542):**

  ```lm2
  net\ssh\libssh2\publickey_init(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_publickey_init

  Запуск подсистемы открытых ключей

  </details>

  **Реализация C:** [publickey.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-572)

  Источник: [publickey.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-566) · [libssh2_publickey.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:31536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31536)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_46bcbc15085bfab4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_init](https://libssh2.org/libssh2_publickey_init.html) · [Исходник C: libssh2_publickey.h:87 (libssh2: libssh2_publickey_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:31536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31536)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`agent` — объект агента; `path` задаёт путь его сокета для последующего подключения.

- [`net\ssh\agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L29857)

  libssh2_agent_set_identity_path()

  **Форма вызова [`libssh2_agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L29857):**

  ```lm2
  net\ssh\libssh2\agent_set_identity_path(input_agent input_path)
  ```

  <a id="worked-capi_ac1ee00684dbfb77"></a>
  **Пример на LMX · `libssh2_agent_set_identity_path`**

  Вызовем `agent_set_identity_path` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\ssh\libssh2\agent_set_identity_path(agent path)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позволяет использовать собственный путь к socket идентификатора агента за пределами среды SSH_AUTH_SOCK.

  libssh2_agent_set_identity_path

  Позволяет использовать собственный путь к socket агента за пределами среды SSH_AUTH_SOCK.

  </details>

  **Реализация C:** [agent.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-1005)

  Источник: [agent.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-998) · [libssh2.h:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1440) · [Адаптер LMX: net.lm2:29850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29850)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_ac1ee00684dbfb77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_set_identity_path](https://libssh2.org/libssh2_agent_set_identity_path.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-channels"></a>
## Каналы и команды

Канал удерживает отдельный поток обмена внутри SSH-сеанса, включая команды, shell и перенаправление.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel` — канал: close начинает закрытие, wait_closed ожидает его завершения, free освобождает объект канала.

- [`net\ssh\channel_close`](../../docs/core_catalog/bindings/net.lm2#L31365)

  libssh2_channel_close

  **Фрагмент исходного примера:**

  ```c
      }
      else
          break;
  }
  exitcode = 127;
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_channel_close`](../../docs/core_catalog/bindings/net.lm2#L31365):**

  ```lm2
  net\ssh\libssh2\channel_close(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрыть канал

  </details>

  **Реализация C:** [channel.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2735)

  Источник: [channel.c:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2729) · [libssh2.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1045) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_29cb60341dd84180).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_close](https://libssh2.org/libssh2_channel_close.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_free`](../../docs/core_catalog/bindings/net.lm2#L31377)

  libssh2_channel_free

  **Фрагмент исходного примера:**

  ```c
          fprintf(stderr, "\nGot signal: %s\n", exitsignal);
      else
          fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
                  exitcode, (long)bytecount);

      libssh2_channel_free(channel);
      channel = NULL;

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_channel_free`](../../docs/core_catalog/bindings/net.lm2#L31377):**

  ```lm2
  net\ssh\libssh2\channel_free(input_channel)
  ```

  <a id="worked-capi_f1699f30b1988a24"></a>
  **Пример на LMX · `libssh2_channel_free`**

  Сверим ответ `channel_free` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\channel_free(channel)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Убедитесь, что канал закрыт, затем удалите канал из сеанса и освободите его ресурсы.

  Возвращает 0 в случае успеха, отрицательный результат в случае неудачи.

  </details>

  **Реализация C:** [channel.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2902)

  Источник: [channel.c:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2893) · [libssh2.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1047) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f1699f30b1988a24).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_free](https://libssh2.org/libssh2_channel_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L31401)

  libssh2_channel_wait_closed

  **Форма вызова [`libssh2_channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L31401):**

  ```lm2
  net\ssh\libssh2\channel_wait_closed(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ожидание закрытия канала после EOF

  </details>

  **Реализация C:** [channel.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2796)

  Источник: [channel.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2790) · [libssh2.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1046) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_bc98da778b57d7d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_wait_closed](https://libssh2.org/libssh2_channel_wait_closed.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `channel`, `listener` | Сеанс создаёт каналы; channel — действующий канал, listener принимает или отменяет удалённое перенаправление. |
| `host`, `port`, `socket_path`, `shost`, `sport`, `bound_port`, `queue_maxsize` | host/port или socket_path выбирает адрес назначения; shost/sport описывает источник соединения. Listen возвращает фактический порт через bound_port, queue_maxsize ограничивает очередь. |
| `channel_type`, `channel_type_len`, `window_size`, `packet_size`, `request`, `request_len`, `message`, `message_len` | Open получает тип канала, начальное окно и максимальный пакет. Process_startup задаёт request, например exec; message содержит данные запроса. Строковые длины и размеры — байты. |
| `stream_id`, `streamid`, `buf`, `buflen`, `extended`, `ignore_mode` | Read заполняет buf, write читает его; buflen — байты. stream_id/streamid выбирает поток канала; extended выбирает дополнительные данные, ignore_mode — их обработку. |
| `adjustment`, `force`, `storewindow`, `read_avail`, `window_size_initial` | adjustment увеличивает окно приёма в байтах, force требует немедленной отправки изменения. Выходы сообщают новое/начальное окно и доступные для чтения байты. |
| `term`, `term_len`, `modes`, `modes_len`, `width`, `height`, `width_px`, `height_px` | PTY получает имя терминала и закодированные режимы с байтовыми длинами; width/height — столбцы/строки, width_px/height_px — пиксели. |
| `signame`, `signame_len`, `single_connection`, `auth_proto`, `auth_cookie`, `screen_number` | signame задаёт отправляемый сигнал. Для X11 single_connection ограничивает число соединений, auth_proto/auth_cookie задают аутентификацию, screen_number выбирает экран. |

- [`net\ssh\channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L30497)

  libssh2_channel_direct_streamlocal_ex

  **Форма вызова [`libssh2_channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L30497):**

  ```lm2
  net\ssh\libssh2\channel_direct_streamlocal_ex(input_session input_socket_path input_shost input_sport)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Туннель TCP/IP подключитесь через сеанс SSH к прямому socket UNIX.

  </details>

  **Реализация C:** [channel.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-521)

  Источник: [channel.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-515) · [libssh2.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-856) · [Адаптер LMX: net.lm2:30485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30485)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_5b4de338abe80f04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_direct_streamlocal_ex](https://libssh2.org/libssh2_channel_direct_streamlocal_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L30516)

  libssh2_channel_direct_tcpip_ex

  **Форма вызова [`libssh2_channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L30516):**

  ```lm2
  net\ssh\libssh2\channel_direct_tcpip_ex(input_session input_host input_port input_shost input_sport)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Туннель TCP/IP подключитесь через сеанс SSH к прямому хосту/порту.

  </details>

  **Реализация C:** [channel.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-443)

  Источник: [channel.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-437) · [libssh2.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-850) · [Адаптер LMX: net.lm2:30502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30502)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_0d07ae9c9df07499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_direct_tcpip_ex](https://libssh2.org/libssh2_channel_direct_tcpip_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_eof`](../../docs/core_catalog/bindings/net.lm2#L31371)

  libssh2_channel_eof

  **Форма вызова [`libssh2_channel_eof`](../../docs/core_catalog/bindings/net.lm2#L31371):**

  ```lm2
  net\ssh\libssh2\channel_eof(input_channel)
  ```

  <a id="worked-capi_4bbed693c5d12453"></a>
  **Пример на LMX · `libssh2_channel_eof`**

  Сверим ответ `channel_eof` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\channel_eof(channel)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтение статуса eof канала

  </details>

  **Реализация C:** [channel.c:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2544)

  Источник: [channel.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2538) · [libssh2.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1043) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4bbed693c5d12453).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_eof](https://libssh2.org/libssh2_channel_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L30039)

  libssh2_channel_flush_ex

  **Форма вызова [`libssh2_channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L30039):**

  ```lm2
  net\ssh\libssh2\channel_flush_ex(input_channel input_streamid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбросить данные из одного (или всех) stream. Возвращает количество сброшенных byte или отрицательное значение в случае сбоя.

  </details>

  **Реализация C:** [channel.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1768)

  Источник: [channel.c:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1761) · [libssh2.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1028) · [Адаптер LMX: net.lm2:30031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30031)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c7a3771913413b26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_flush_ex](https://libssh2.org/libssh2_channel_flush_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L31438)

  libssh2_channel_forward_accept

  **Форма вызова [`libssh2_channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L31438):**

  ```lm2
  net\ssh\libssh2\channel_forward_accept(input_listener)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Принять соединение

  </details>

  **Реализация C:** [channel.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-865)

  Источник: [channel.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-859) · [libssh2.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-870) · [Адаптер LMX: net.lm2:31432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31432)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a7569e0363015ed4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_accept](https://libssh2.org/libssh2_channel_forward_accept.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L31428)

  libssh2_channel_forward_cancel

  **Форма вызова [`libssh2_channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L31428):**

  ```lm2
  net\ssh\libssh2\channel_forward_cancel(input_listener)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прекратить прослушивание удаленного порта и освободить прослушиватель. Отбросить все ожидающие (un-accept()) соединения.

  Возвращает 0 в случае успеха, LIBSSH2_ERROR_EAGAIN в случае блокировки, -1 в случае ошибки.

  </details>

  **Реализация C:** [channel.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-809)

  Источник: [channel.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-800) · [libssh2.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-867) · [Адаптер LMX: net.lm2:31422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31422)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_84ab3728bf1adf4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_cancel](https://libssh2.org/libssh2_channel_forward_cancel.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L30556)

  libssh2_channel_forward_listen_ex

  **Форма вызова [`libssh2_channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L30556):**

  ```lm2
  net\ssh\libssh2\channel_forward_listen_ex(input_session input_host input_port input_bound_port input_queue_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Привяжите порт на удаленном хосте и прослушивайте соединения

  </details>

  **Реализация C:** [channel.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-696)

  Источник: [channel.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-690) · [libssh2.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:30542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30542)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_646dc8de5f49b8cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_listen_ex](https://libssh2.org/libssh2_channel_forward_listen_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_handle_extended_data`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_a327227147429239)

  libssh2_channel_handle_extended_data (устарело, не используйте!)

  **Форма вызова `libssh2_channel_handle_extended_data`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как extended data должны представляться вызывающему приложению? Оставить их в отдельных
  channels[_read() _read_stdder()]? (NORMAL) Объединить extended data со
  standard data? [всё через _read()]? (MERGE) Полностью игнорировать [отбрасывать
  поступающие packets]? (IGNORE)

  </details>

  **Реализация C:** [channel.c:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2051)

  Источник: [channel.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2042) · [libssh2.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1005) · [Описание LMX: systems_libssh2.lmx:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-119)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a327227147429239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_handle_extended_data](https://libssh2.org/libssh2_channel_handle_extended_data.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L30027)

  libssh2_channel_handle_extended_data2

  **Форма вызова [`libssh2_channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L30027):**

  ```lm2
  net\ssh\libssh2\channel_handle_extended_data2(input_channel input_ignore_mode)
  ```

  **Реализация C:** [channel.c:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2028)

  Источник: [channel.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2023) · [libssh2.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1008) · [Адаптер LMX: net.lm2:30019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30019)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_efdfa59577d4b8a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_handle_extended_data2](https://libssh2.org/libssh2_channel_handle_extended_data2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L30705)

  Возвращается любой function, которая блокируется во время операции чтения/записи.

  **Форма вызова [`libssh2_channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L30705):**

  ```lm2
  net\ssh\libssh2\channel_open_ex(input_session input_channel_type input_channel_type_len input_window_size input_packet_size input_message input_message_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_channel_open_ex

  Установите общий канал сеанса

  </details>

  **Реализация C:** [channel.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-358)

  Источник: [channel.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-352) · [libssh2.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-835) · [Адаптер LMX: net.lm2:30687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30687)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_8795cf0e3701a886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_open_ex](https://libssh2.org/libssh2_channel_open_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L29946)

  libssh2_channel_process_startup

  **Форма вызова [`libssh2_channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L29946):**

  ```lm2
  net\ssh\libssh2\channel_process_startup(input_channel input_request input_request_len input_message input_message_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примитив для libssh2_channel_(оболочка|exec|подсистема)

  </details>

  **Реализация C:** [channel.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1634)

  Источник: [channel.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1628) · [libssh2.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-922) · [Адаптер LMX: net.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29932)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_ae41489e08b6da18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_process_startup](https://libssh2.org/libssh2_channel_process_startup.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30110)

  libssh2_channel_read_ex

  **Форма вызова [`libssh2_channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30110):**

  ```lm2
  net\ssh\libssh2\channel_read_ex(input_channel input_stream_id input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтение данных из канала (блокировка или неблокировка в зависимости от установленного состояния)

  Когда это делается без блокировки, важно не возвращать 0 до тех пор, пока текущий канал чтения не будет завершен. Если мы читаем данные из сети, но в buffer нет payload, мы должны обязательно вернуть LIBSSH2_ERROR_EAGAIN.

  Эта function сначала проверяет наличие достаточного окна приема для приема всего содержимого buffer. Приложение может выбрать
  отрегулируйте окно приема, чтобы повысить производительность передачи.

  </details>

  **Реализация C:** [channel.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2242)

  Источник: [channel.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2227) · [libssh2.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-938) · [Адаптер LMX: net.lm2:30098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30098)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_201906a64d697ce9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_read_ex](https://libssh2.org/libssh2_channel_read_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_receive_window_adjust`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_6aca0076577e2710)

  libssh2_channel_receive_window_adjust (устарело, не используйте!)

  **Форма вызова `libssh2_channel_receive_window_adjust`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

  Возвращает новый размер окна приема (в понимании удаленной стороны).
  Обратите внимание, что он также может вернуть EAGAIN, что очень глупо.

  </details>

  **Реализация C:** [channel.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1946)

  Источник: [channel.c:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1934) · [libssh2.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-961) · [Описание LMX: systems_libssh2.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_6aca0076577e2710).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_receive_window_adjust](https://libssh2.org/libssh2_channel_receive_window_adjust.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L30180)

  libssh2_channel_receive_window_adjust2

  **Форма вызова [`libssh2_channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L30180):**

  ```lm2
  net\ssh\libssh2\channel_receive_window_adjust2(input_channel input_adjustment input_force input_storewindow)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

  Сохраняет новый размер окна приема в данных, на которые указывает 'window'.

  Возвращает error code "normal": 0 — в случае успеха, отрицательный — в случае неудачи.

  </details>

  **Реализация C:** [channel.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1979)

  Источник: [channel.c:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1967) · [libssh2.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-966) · [Адаптер LMX: net.lm2:30167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30167)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_557b5bc57d5cd720).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_receive_window_adjust2](https://libssh2.org/libssh2_channel_receive_window_adjust2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L29991)

  libssh2_channel_request_pty_ex Да... Запросить PTY

  **Форма вызова [`libssh2_channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L29991):**

  ```lm2
  net\ssh\libssh2\channel_request_pty_ex(input_channel input_term input_term_len input_modes input_modes_len input_width input_height input_width_px input_height_px)
  ```

  **Реализация C:** [channel.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1272)

  Источник: [channel.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1267) · [libssh2.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-885) · [Адаптер LMX: net.lm2:29969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29969)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d46838c0bd6285d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_pty_ex](https://libssh2.org/libssh2_channel_request_pty_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L31395)

  libssh2_channel_send_eof

  **Форма вызова [`libssh2_channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L31395):**

  ```lm2
  net\ssh\libssh2\channel_send_eof(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправить EOF на канал

  </details>

  **Реализация C:** [channel.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2527)

  Источник: [channel.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2521) · [libssh2.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1042) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c7dea1e9c895aacf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_send_eof](https://libssh2.org/libssh2_channel_send_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L29927)

  **Форма вызова [`libssh2_channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L29927):**

  ```lm2
  net\ssh\libssh2\channel_signal_ex(input_channel input_signame input_signame_len)
  ```

  **Реализация C:** [channel.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-3063)

  Источник: [libssh2.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-916) · [Адаптер LMX: net.lm2:29918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29918)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_617e229cdc8a9574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_signal_ex](https://libssh2.org/libssh2_channel_signal_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L31407)

  libssh2_channel_wait_eof

  **Форма вызова [`libssh2_channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L31407):**

  ```lm2
  net\ssh\libssh2\channel_wait_eof(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ожидаю канал EOF

  </details>

  **Реализация C:** [channel.c:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2635)

  Источник: [channel.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2629) · [libssh2.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1044) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f4f7fb14a0a26456).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_wait_eof](https://libssh2.org/libssh2_channel_wait_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30162)

  **Форма вызова [`libssh2_channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L30162):**

  ```lm2
  net\ssh\libssh2\channel_window_read_ex(input_channel input_read_avail input_window_size_initial)
  ```

  **Реализация C:** [channel.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2922)

  Источник: [libssh2.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-952) · [Адаптер LMX: net.lm2:30152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30152)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_00a091b3db677d48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_window_read_ex](https://libssh2.org/libssh2_channel_window_read_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30147)

  libssh2_channel_window_write_ex

  **Форма вызова [`libssh2_channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30147):**

  ```lm2
  net\ssh\libssh2\channel_window_write_ex(input_channel input_window_size_initial)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверить состояние окна записи. Возвращает количество byte, которые можно безопасно записать в канал без блокировки. window_size_initial (если передан) будет заполнен размером начального окна, как определено запросом channel_open.

  </details>

  **Реализация C:** [channel.c:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2978)

  Источник: [channel.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2969) · [libssh2.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:30138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30138)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_98c75183f8d2440e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_window_write_ex](https://libssh2.org/libssh2_channel_window_write_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30075)

  libssh2_channel_write_ex

  **Форма вызова [`libssh2_channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L30075):**

  ```lm2
  net\ssh\libssh2\channel_write_ex(input_channel input_stream_id input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправка данных в канал

  </details>

  **Реализация C:** [channel.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2476)

  Источник: [channel.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2470) · [libssh2.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-971) · [Адаптер LMX: net.lm2:30063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30063)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_33ed26c8697e55d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_write_ex](https://libssh2.org/libssh2_channel_write_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L30058)

  libssh2_channel_x11_req_ex Переадресация запроса X11

  **Форма вызова [`libssh2_channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L30058):**

  ```lm2
  net\ssh\libssh2\channel_x11_req_ex(input_channel input_single_connection input_auth_proto input_auth_cookie input_screen_number)
  ```

  **Реализация C:** [channel.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1504)

  Источник: [channel.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1499) · [libssh2.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-908) · [Адаптер LMX: net.lm2:30044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30044)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_313bc317232d20b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_x11_req_ex](https://libssh2.org/libssh2_channel_x11_req_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L30015)

  libssh2_poll_channel_read

  **Форма вызова [`libssh2_poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L30015):**

  ```lm2
  net\ssh\libssh2\poll_channel_read(input_channel input_extended)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0, если на канале не ожидаются данные, и не 0, если данные доступны.

  </details>

  **Реализация C:** [session.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1532)

  Источник: [session.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1525) · [libssh2.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-948) · [Адаптер LMX: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30007)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_ced40319b1b973c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_poll_channel_read](https://libssh2.org/libssh2_poll_channel_read.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `sftp` | channel — канал удалённого процесса; sftp — подсистема, канал которой возвращает get_channel. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Выходы получают сигнал завершения, описание ошибки и язык с отдельными байтовыми длинами. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size меняет размер терминала: столбцы/строки и дополнительный размер в пикселях. |

- [`net\ssh\channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L30133)

  libssh2_channel_get_exit_signal

  **Фрагмент исходного примера:**

  ```c
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }

  if(exitsignal)
      fprintf(stderr, "\nGot signal: %s\n", exitsignal);
  else
      fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L30133):**

  ```lm2
  net\ssh\libssh2\channel_get_exit_signal(input_channel input_exitsignal input_exitsignal_len input_errmsg input_errmsg_len input_langtag input_langtag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите сигнал выхода (без начального "SIG"), сообщение об ошибке и языковой тег во вновь выделенные buffer указанной длины.  Вызывающий объект может использовать pointer NULL, чтобы указать, что значение не следует устанавливать.
  Переменные *_len устанавливаются, если они не являются NULL, даже если соответствующий строковый parameter равен NULL.  Возвращает LIBSSH2_ERROR_NONE в случае успеха или error code API.

  </details>

  **Реализация C:** [channel.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1808)

  Источник: [channel.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1797) · [libssh2.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1035) · [Адаптер LMX: net.lm2:30115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30115)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c869d83719fe01ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_get_exit_signal](https://libssh2.org/libssh2_channel_get_exit_signal.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L31383)

  libssh2_channel_get_exit_status

  **Фрагмент исходного примера:**

  ```c
  exitcode = 127;
  while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
      waitsocket(sock, session);

  if(rc == 0) {
      exitcode = libssh2_channel_get_exit_status(channel);
      libssh2_channel_get_exit_signal(channel, &exitsignal,
                                      NULL, NULL, NULL, NULL, NULL);
  }

  if(exitsignal)
      fprintf(stderr, "\nGot signal: %s\n", exitsignal);
  else
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L31383):**

  ```lm2
  net\ssh\libssh2\channel_get_exit_status(input_channel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернуть статус выхода программы канала. Обратите внимание, что фактический протокол предоставляет полный 32-битный код, возвращаемый этой function.  Мы не можем злоупотреблять этим, чтобы возвращать значения ошибок в случае ошибок, поэтому мы возвращаем ноль, если канал NULL.

  </details>

  **Реализация C:** [channel.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1789)

  Источник: [channel.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1780) · [libssh2.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1034) · [Адаптер LMX: net.lm2:31359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31359)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_8c6a767239004f0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_get_exit_status](https://libssh2.org/libssh2_channel_get_exit_status.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L30093)

  **Форма вызова [`libssh2_channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L30093):**

  ```lm2
  net\ssh\libssh2\channel_request_pty_size_ex(input_channel input_width input_height input_width_px input_height_px)
  ```

  **Реализация C:** [channel.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1348)

  Источник: [libssh2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-901) · [Адаптер LMX: net.lm2:30080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30080)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b28aafd557264b20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_pty_size_ex](https://libssh2.org/libssh2_channel_request_pty_size_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L31583)

  libssh2_sftp_get_channel Верните канал sftp, тогда вызывающий абонент сможет управлять поведением канала.

  **Форма вызова [`libssh2_sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L31583):**

  ```lm2
  net\ssh\libssh2\sftp_get_channel(input_sftp)
  ```

  <a id="worked-capi_1f9eb3e647267e4f"></a>
  **Пример на LMX · `libssh2_sftp_get_channel`**

  Сохраним адрес, возвращённый `sftp_get_channel`, и проверим его перед обращением к данным.

  ```lm2
  @net\ssh\libssh2\LIBSSH2_CHANNEL: address := net\ssh\libssh2\sftp_get_channel(sftp)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sftp.c:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3968)

  Источник: [sftp.c:3964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3964) · [libssh2_sftp.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:31577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31577)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1f9eb3e647267e4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_get_channel](https://libssh2.org/libssh2_sftp_get_channel.html) · [Исходник C: libssh2_sftp.h:226 (libssh2: libssh2_sftp_get_channel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:31577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31577)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `blocking` | Канал и флаг блокирующего режима; режим связан с содержащим канал сеансом. |
| `varname`, `varname_len`, `value`, `value_len` | Имя и значение переменной окружения удалённого процесса, каждое со своей байтовой длиной. |

- [`net\ssh\channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30003)

  libssh2_channel_set_blocking

  **Форма вызова [`libssh2_channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L30003):**

  ```lm2
  net\ssh\libssh2\channel_set_blocking(input_channel input_blocking)
  ```

  <a id="worked-capi_076f159eff9774af"></a>
  **Пример на LMX · `libssh2_channel_set_blocking`**

  Вызовем `channel_set_blocking` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\ssh\libssh2\channel_set_blocking(channel blocking)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включите или выключите блокировку канала BEHAVIOR. socket останется неблокирующим.

  </details>

  **Реализация C:** [channel.c:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1657)

  Источник: [channel.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1650) · [libssh2.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-992) · [Адаптер LMX: net.lm2:29996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29996)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_076f159eff9774af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_set_blocking](https://libssh2.org/libssh2_channel_set_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L29964)

  libssh2_channel_setenv_ex

  **Форма вызова [`libssh2_channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L29964):**

  ```lm2
  net\ssh\libssh2\channel_setenv_ex(input_channel input_varname input_varname_len input_value input_value_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите переменную среды перед запросом оболочки/программы/подсистемы

  </details>

  **Реализация C:** [channel.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-992)

  Источник: [channel.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-986) · [libssh2.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-872) · [Адаптер LMX: net.lm2:29950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29950)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a893b43d8abf410e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_setenv_ex](https://libssh2.org/libssh2_channel_setenv_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

<a id="purpose-files"></a>
## Передача файлов

SFTP и SCP задают файловый обмен с собственными дескрипторами и состоянием передачи.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `sftp`, `handle` | Сеанс SCP, подсистема SFTP или открытый файловый/каталожный handle выбирает объект операции. |
| `path`, `path_len`, `filename`, `filename_len`, `source_filename`, `srouce_filename_len`, `dest_filename`, `dest_filename_len` | Пути задают файл, каталог либо источник/назначение переименования; парные длины — байты. Имя srouce_filename_len сохраняет написание нативного API. |
| `flags`, `mode`, `open_type`, `size`, `mtime`, `atime` | flags задаёт режим открытия/переименования, mode — права, open_type — файл или каталог. SCP получает размер в байтах и времена изменения/доступа в секундах Unix. |
| `sb`, `attrs`, `setstat`, `stat_type`, `st` | SCP recv заполняет sb. Stat/fstat читает или записывает attrs в зависимости от stat_type/setstat; open_ex_r и readdir возвращают attrs. Statvfs записывает сведения файловой системы в st. |
| `buffer`, `buffer_maxlen`, `count`, `longentry`, `longentry_maxlen`, `offset` | Read/readdir заполняет buffer ёмкостью buffer_maxlen, write читает count байтов. Readdir может вернуть длинную запись в longentry. Seek задаёт абсолютное смещение offset в байтах. |
| `target`, `target_len`, `link_type` | link_type выбирает создание ссылки, чтение ссылки или разрешение пути; target — входной путь для создания либо выходной буфер ёмкостью target_len для чтения. |

- [`net\ssh\scp_recv`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_f28f18025ebd8d5b)

  libssh2_scp_recv

  **Форма вызова `libssh2_scp_recv`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел

  Откройте канал и запросите удаленный файл через SCP.  При этом принимаются файлы размером более 2 GB, , но невозможно сообщить правильный размер на платформах, где member st_size структуры stat ограничен 2 GB (e.g. окна).

  </details>

  **Реализация C:** [scp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-807)

  Источник: [scp.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-796) · [libssh2.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1051) · [Описание LMX: systems_libssh2.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f28f18025ebd8d5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_recv](https://libssh2.org/libssh2_scp_recv.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L30592)

  Используйте libssh2_scp_recv2() для поддержки больших (> 2 ГБ) файлов в Windows.

  **Форма вызова [`libssh2_scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L30592):**

  ```lm2
  net\ssh\libssh2\scp_recv2(input_session input_path input_sb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_scp_recv2

  Откройте канал и запросите удаленный файл через SCP.  Это поддерживает файлы размером > 2 ГБ на платформах, которые это поддерживают.

  </details>

  **Реализация C:** [scp.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-842)

  Источник: [scp.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-834) · [libssh2.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1055) · [Адаптер LMX: net.lm2:30582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30582)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_10b582d6f0c5d488).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_recv2](https://libssh2.org/libssh2_scp_recv2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_send64`](../../docs/core_catalog/bindings/net.lm2#L30537)

  libssh2_scp_send64

  **Форма вызова [`libssh2_scp_send64`](../../docs/core_catalog/bindings/net.lm2#L30537):**

  ```lm2
  net\ssh\libssh2\scp_send64(input_session input_path input_mode input_size input_mtime input_atime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправьте файл с помощью SCP.

  </details>

  **Реализация C:** [scp.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1178)

  Источник: [scp.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1172) · [libssh2.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1064) · [Адаптер LMX: net.lm2:30521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30521)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f7c5ff43bfaa6a6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_send64](https://libssh2.org/libssh2_scp_send64.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L30577)

  libssh2_scp_send_ex

  **Форма вызова [`libssh2_scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L30577):**

  ```lm2
  net\ssh\libssh2\scp_send_ex(input_session input_path input_mode input_size input_mtime input_atime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправьте файл, используя SCP. Старый API.

  </details>

  **Реализация C:** [scp.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1162)

  Источник: [scp.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1156) · [libssh2.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1059) · [Адаптер LMX: net.lm2:30561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30561)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_bdd56adb547cf008).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_send_ex](https://libssh2.org/libssh2_scp_send_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L31471)

  libssh2_session_block_directions

  **Фрагмент исходного примера:**

  ```c
  #if defined(__GNUC__)
  #pragma GCC diagnostic pop
  #endif

      /* now make sure we wait in the correct direction */
      dir = libssh2_session_block_directions(session);

      if(dir & LIBSSH2_SESSION_BLOCK_INBOUND)
          readfd = &fd;

      if(dir & LIBSSH2_SESSION_BLOCK_OUTBOUND)
          writefd = &fd;

  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L31471):**

  ```lm2
  net\ssh\libssh2\session_block_directions(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить заблокированное направление, когда function возвращает LIBSSH2_ERROR_EAGAIN. Возвращает LIBSSH2_SOCKET_BLOCK_INBOUND, если Recv() заблокирован, или LIBSSH2_SOCKET_BLOCK_OUTBOUND, если send() заблокирован.

  </details>

  **Реализация C:** [session.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1938)

  Источник: [session.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1930) · [libssh2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_155648a6f97585a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_block_directions](https://libssh2.org/libssh2_session_block_directions.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L31057)

  libssh2_sftp_fstat_ex Получить или установить статистику файла

  **Форма вызова [`libssh2_sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L31057):**

  ```lm2
  net\ssh\libssh2\sftp_fstat_ex(input_handle input_attrs input_setstat)
  ```

  **Реализация C:** [sftp.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2527)

  Источник: [sftp.c:2523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2523) · [libssh2_sftp.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:31046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31046)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_bcd4fd3e5b3d0d83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fstat_ex](https://libssh2.org/libssh2_sftp_fstat_ex.html) · [Исходник C: libssh2_sftp.h:283 (libssh2: libssh2_sftp_fstat_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:31046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31046)

- [`net\ssh\sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L31072)

  libssh2_sftp_fstatvfs Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка fstatvfs@openssh.com на сервере)

  **Форма вызова [`libssh2_sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L31072):**

  ```lm2
  net\ssh\libssh2\sftp_fstatvfs(input_handle input_st)
  ```

  **Реализация C:** [sftp.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3277)

  Источник: [sftp.c:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3272) · [libssh2_sftp.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31062)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4271df1d8bf7937a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fstatvfs](https://libssh2.org/libssh2_sftp_fstatvfs.html) · [Исходник C: libssh2_sftp.h:321 (libssh2: libssh2_sftp_fstatvfs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31062)

- [`net\ssh\sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L31610)

  libssh2_sftp_fsync Зафиксировать данные handle на диске.

  **Форма вызова [`libssh2_sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L31610):**

  ```lm2
  net\ssh\libssh2\sftp_fsync(input_handle)
  ```

  **Реализация C:** [sftp.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2403)

  Источник: [sftp.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2399) · [libssh2_sftp.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-269) · [Адаптер LMX: net.lm2:31598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_e5b955b2b6204c5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fsync](https://libssh2.org/libssh2_sftp_fsync.html) · [Исходник C: libssh2_sftp.h:269 (libssh2: libssh2_sftp_fsync)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-269) · [Адаптер LMX: net.lm2:31598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31598)

- [`net\ssh\sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L31593)

  libssh2_sftp_last_error Возвращает последний error code, о котором сообщил SFTP.

  **Фрагмент исходного примера:**

  ```c
  /* Request a file via SFTP */
  sftp_handle = libssh2_sftp_open(sftp_session, sftppath,
                                  LIBSSH2_FXF_READ, 0);
  if(!sftp_handle) {
      fprintf(stderr, "Unable to open file with SFTP: %ld\n",
              libssh2_sftp_last_error(sftp_session));
      goto shutdown;
  }

  fprintf(stderr, "libssh2_sftp_open() is done, now receive data.\n");
  do {
      char mem[1024];
      ssize_t nread;
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L31593):**

  ```lm2
  net\ssh\libssh2\sftp_last_error(input_sftp)
  ```

  **Реализация C:** [sftp.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3956)

  Источник: [sftp.c:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3952) · [libssh2_sftp.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:31587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31587)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_2179e8f3ca5e952b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_last_error](https://libssh2.org/libssh2_sftp_last_error.html) · [Исходник C: libssh2_sftp.h:225 (libssh2: libssh2_sftp_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:31587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31587)

- [`net\ssh\sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31251)

  libssh2_sftp_mkdir_ex Создайте каталог SFTP.

  **Форма вызова [`libssh2_sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31251):**

  ```lm2
  net\ssh\libssh2\sftp_mkdir_ex(input_sftp input_path input_path_len input_mode)
  ```

  **Реализация C:** [sftp.c:3532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3532)

  Источник: [sftp.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3528) · [libssh2_sftp.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-329) · [Адаптер LMX: net.lm2:31239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4b193c5b48d3f857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_mkdir_ex](https://libssh2.org/libssh2_sftp_mkdir_ex.html) · [Исходник C: libssh2_sftp.h:329 (libssh2: libssh2_sftp_mkdir_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-329) · [Адаптер LMX: net.lm2:31239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31239)

- [`net\ssh\sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L31295)

  Операции с файлами/каталогами

  **Форма вызова [`libssh2_sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L31295):**

  ```lm2
  net\ssh\libssh2\sftp_open_ex(input_sftp input_filename input_filename_len input_flags input_mode input_open_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_sftp_open_ex

  </details>

  **Реализация C:** [sftp.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1364)

  Источник: [sftp.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1361) · [libssh2_sftp.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-228) · [Адаптер LMX: net.lm2:31278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31278)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_447cc4fe1e29752f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_open_ex](https://libssh2.org/libssh2_sftp_open_ex.html) · [Исходник C: libssh2_sftp.h:230 (libssh2: libssh2_sftp_open_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-230) · [Адаптер LMX: net.lm2:31278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31278)

- [`net\ssh\sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L31163)

  libssh2_sftp_open_ex_r

  **Форма вызова [`libssh2_sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L31163):**

  ```lm2
  net\ssh\libssh2\sftp_open_ex_r(input_sftp input_filename input_filename_len input_flags input_mode input_open_type input_attrs)
  ```

  **Реализация C:** [sftp.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1382)

  Источник: [sftp.c:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1379) · [libssh2_sftp.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-244) · [Адаптер LMX: net.lm2:31143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31143)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_85130bc48d4a9b2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_open_ex_r](https://libssh2.org/libssh2_sftp_open_ex_r.html) · [Исходник C: libssh2_sftp.h:244 (libssh2: libssh2_sftp_open_ex_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-244) · [Адаптер LMX: net.lm2:31143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31143)

- [`net\ssh\sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31119)

  libssh2_sftp_posix_rename_ex Переименуйте файл на удаленном сервере, используя расширение posix-rename@openssh.com.

  **Форма вызова [`libssh2_sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31119):**

  ```lm2
  net\ssh\libssh2\sftp_posix_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len)
  ```

  **Реализация C:** [sftp.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3137)

  Источник: [sftp.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3132) · [libssh2_sftp.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:31104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_825dc0350b0b3808).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_posix_rename_ex](https://libssh2.org/libssh2_sftp_posix_rename_ex.html) · [Исходник C: libssh2_sftp.h:306 (libssh2: libssh2_sftp_posix_rename_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:31104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31104)

- [`net\ssh\sftp_read`](../../docs/core_catalog/bindings/net.lm2#L31087)

  libssh2_sftp_read Чтение из file handle SFTP.

  **Фрагмент исходного примера:**

  ```c
      char mem[1024];
      ssize_t nread;

      /* loop until we fail */
      fprintf(stderr, "libssh2_sftp_read().\n");
      nread = libssh2_sftp_read(sftp_handle, mem, sizeof(mem));
      if(nread > 0) {
          write(1, mem, (size_t)nread);
      }
      else {
          break;
      }
  } while(1);
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_sftp_read`](../../docs/core_catalog/bindings/net.lm2#L31087):**

  ```lm2
  net\ssh\libssh2\sftp_read(input_handle input_buffer input_buffer_maxlen)
  ```

  **Реализация C:** [sftp.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1797)

  Источник: [sftp.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1793) · [libssh2_sftp.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-255) · [Адаптер LMX: net.lm2:31077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31077)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_93a9ba4deae5aca9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_read](https://libssh2.org/libssh2_sftp_read.html) · [Исходник C: libssh2_sftp.h:255 (libssh2: libssh2_sftp_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-255) · [Адаптер LMX: net.lm2:31077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31077)

- [`net\ssh\sftp_readdir_ex`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_57278a8942ada1d9)

  **Форма вызова `libssh2_sftp_readdir_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  **Реализация C:** [sftp.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2030)

  Источник: [libssh2_sftp.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-258) · [Описание LMX: systems_libssh2.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_57278a8942ada1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_readdir_ex](https://libssh2.org/libssh2_sftp_readdir_ex.html) · [Исходник C: libssh2_sftp.h:258 (libssh2: libssh2_sftp_readdir_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-258) · [Описание LMX: systems_libssh2.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-240)

- [`net\ssh\sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31214)

  Разные операции

  **Форма вызова [`libssh2_sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L31214):**

  ```lm2
  net\ssh\libssh2\sftp_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_sftp_rename_ex Переименование файла на удаленном сервере.

  </details>

  **Реализация C:** [sftp.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3007)

  Источник: [sftp.c:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3003) · [libssh2_sftp.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:31197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_0a968e5e684d38e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_rename_ex](https://libssh2.org/libssh2_sftp_rename_ex.html) · [Исходник C: libssh2_sftp.h:292 (libssh2: libssh2_sftp_rename_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:31197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31197)

- [`net\ssh\sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31192)

  libssh2_sftp_rmdir_ex Удалить каталог

  **Форма вызова [`libssh2_sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L31192):**

  ```lm2
  net\ssh\libssh2\sftp_rmdir_ex(input_sftp input_path input_path_len)
  ```

  **Реализация C:** [sftp.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3636)

  Источник: [sftp.c:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3632) · [libssh2_sftp.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-335) · [Адаптер LMX: net.lm2:31182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31182)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_4ad12504d74337fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_rmdir_ex](https://libssh2.org/libssh2_sftp_rmdir_ex.html) · [Исходник C: libssh2_sftp.h:335 (libssh2: libssh2_sftp_rmdir_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-335) · [Адаптер LMX: net.lm2:31182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31182)

- [`net\ssh\sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L31099)

  libssh2_sftp_seek Установить pointer чтения/записи в произвольную позицию в файле.

  **Форма вызова [`libssh2_sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L31099):**

  ```lm2
  net\ssh\libssh2\sftp_seek(input_handle input_offset)
  ```

  **Реализация C:** [sftp.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2569)

  Источник: [sftp.c:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2565) · [libssh2_sftp.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-275) · [Адаптер LMX: net.lm2:31092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31092)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b6a32bd3b0c4746a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_seek](https://libssh2.org/libssh2_sftp_seek.html) · [Исходник C: libssh2_sftp.h:275 (libssh2: libssh2_sftp_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-275) · [Адаптер LMX: net.lm2:31092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31092)

- [`net\ssh\sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L31041)

  libssh2_sftp_seek64 Установить pointer чтения/записи в произвольную позицию в файле.

  **Форма вызова [`libssh2_sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L31041):**

  ```lm2
  net\ssh\libssh2\sftp_seek64(input_handle input_offset)
  ```

  **Реализация C:** [sftp.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2543)

  Источник: [sftp.c:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2539) · [libssh2_sftp.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:31034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31034)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_5d90aa1cc207e87c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_seek64](https://libssh2.org/libssh2_sftp_seek64.html) · [Исходник C: libssh2_sftp.h:276 (libssh2: libssh2_sftp_seek64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:31034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31034)

- [`net\ssh\sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L31234)

  libssh2_sftp_stat_ex Статус файла или символической ссылки

  **Форма вызова [`libssh2_sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L31234):**

  ```lm2
  net\ssh\libssh2\sftp_stat_ex(input_sftp input_path input_path_len input_stat_type input_attrs)
  ```

  **Реализация C:** [sftp.c:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3777)

  Источник: [sftp.c:3773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3773) · [libssh2_sftp.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31219)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_5ba3b6e6b339c446).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_stat_ex](https://libssh2.org/libssh2_sftp_stat_ex.html) · [Исходник C: libssh2_sftp.h:341 (libssh2: libssh2_sftp_stat_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31219)

- [`net\ssh\sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L31138)

  libssh2_sftp_statvfs_ex Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка statvfs@openssh.com на сервере)

  **Форма вызова [`libssh2_sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L31138):**

  ```lm2
  net\ssh\libssh2\sftp_statvfs(input_sftp input_path input_path_len input_st)
  ```

  **Реализация C:** [sftp.c:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3412)

  Источник: [sftp.c:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3407) · [libssh2_sftp.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:31124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31124)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_84afa6da9808c7ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_statvfs](https://libssh2.org/libssh2_sftp_statvfs.html) · [Исходник C: libssh2_sftp.h:324 (libssh2: libssh2_sftp_statvfs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:31124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31124)

- [`net\ssh\sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31273)

  libssh2_sftp_symlink_ex Чтение или установка символической ссылки

  **Форма вызова [`libssh2_sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31273):**

  ```lm2
  net\ssh\libssh2\sftp_symlink_ex(input_sftp input_path input_path_len input_target input_target_len input_link_type)
  ```

  **Реализация C:** [sftp.c:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3939)

  Источник: [sftp.c:3935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3935) · [libssh2_sftp.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:31256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31256)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_a3007cba8463940d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_symlink_ex](https://libssh2.org/libssh2_sftp_symlink_ex.html) · [Исходник C: libssh2_sftp.h:356 (libssh2: libssh2_sftp_symlink_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:31256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31256)

- [`net\ssh\sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L31630)

  libssh2_sftp_tell Возвращает текущее offset pointer чтения/записи.

  **Форма вызова [`libssh2_sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L31630):**

  ```lm2
  net\ssh\libssh2\sftp_tell(input_handle)
  ```

  <a id="worked-capi_94d3e65703ee3026"></a>
  **Пример на LMX · `libssh2_sftp_tell`**

  Сверим ответ `sftp_tell` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := net\ssh\libssh2\sftp_tell(handle)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sftp.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2578)

  Источник: [sftp.c:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2574) · [libssh2_sftp.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-280) · [Адаптер LMX: net.lm2:31624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31624)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_94d3e65703ee3026).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_tell](https://libssh2.org/libssh2_sftp_tell.html) · [Исходник C: libssh2_sftp.h:280 (libssh2: libssh2_sftp_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-280) · [Адаптер LMX: net.lm2:31624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31624)

- [`net\ssh\sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L31620)

  libssh2_sftp_tell64 Возвращает текущее offset pointer чтения/записи.

  **Форма вызова [`libssh2_sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L31620):**

  ```lm2
  net\ssh\libssh2\sftp_tell64(input_handle)
  ```

  **Реализация C:** [sftp.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2593)

  Источник: [sftp.c:2589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2589) · [libssh2_sftp.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-281) · [Адаптер LMX: net.lm2:31614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31614)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b507f35658462b24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_tell64](https://libssh2.org/libssh2_sftp_tell64.html) · [Исходник C: libssh2_sftp.h:281 (libssh2: libssh2_sftp_tell64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-281) · [Адаптер LMX: net.lm2:31614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31614)

- [`net\ssh\sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31178)

  libssh2_sftp_unlink_ex Удалить файл с удаленного сервера

  **Форма вызова [`libssh2_sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L31178):**

  ```lm2
  net\ssh\libssh2\sftp_unlink_ex(input_sftp input_filename input_filename_len)
  ```

  **Реализация C:** [sftp.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2868)

  Источник: [sftp.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2864) · [libssh2_sftp.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:31168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31168)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_c5b364146b72541b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_unlink_ex](https://libssh2.org/libssh2_sftp_unlink_ex.html) · [Исходник C: libssh2_sftp.h:315 (libssh2: libssh2_sftp_unlink_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:31168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31168)

- [`net\ssh\sftp_write`](../../docs/core_catalog/bindings/net.lm2#L31029)

  libssh2_sftp_write Запись данных в file handle.

  **Форма вызова [`libssh2_sftp_write`](../../docs/core_catalog/bindings/net.lm2#L31029):**

  ```lm2
  net\ssh\libssh2\sftp_write(input_handle input_buffer input_count)
  ```

  **Реализация C:** [sftp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2298)

  Источник: [sftp.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2294) · [libssh2_sftp.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-267) · [Адаптер LMX: net.lm2:31019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31019)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_f73e2d46aa018fb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_write](https://libssh2.org/libssh2_sftp_write.html) · [Исходник C: libssh2_sftp.h:267 (libssh2: libssh2_sftp_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-267) · [Адаптер LMX: net.lm2:31019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31019)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` — закрываемый файл/каталог; `sftp` — завершаемая подсистема передачи файлов.

- [`net\ssh\sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L31604)

  libssh2_sftp_close_handle

  **Форма вызова [`libssh2_sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L31604):**

  ```lm2
  net\ssh\libssh2\sftp_close_handle(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрыть handle файла или каталога. Также освобождает ресурс handle и отключает его от structure SFTP.

  </details>

  **Реализация C:** [sftp.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2766)

  Источник: [sftp.c:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2760) · [libssh2_sftp.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:31598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_e16496f5ee64722b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_close_handle](https://libssh2.org/libssh2_sftp_close_handle.html) · [Исходник C: libssh2_sftp.h:271 (libssh2: libssh2_sftp_close_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:31598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31598)

- [`net\ssh\sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31573)

  libssh2_sftp_shutdown Отключает подсистему SFTP.

  **Фрагмент исходного примера:**

  ```c
              break;
          }
      } while(1);

      libssh2_sftp_close(sftp_handle);
      libssh2_sftp_shutdown(sftp_session);

  shutdown:

      if(session) {
          libssh2_session_disconnect(session, "Normal Shutdown");
          libssh2_session_free(session);
      }
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L31573):**

  ```lm2
  net\ssh\libssh2\sftp_shutdown(input_sftp)
  ```

  <a id="worked-capi_366f8f706ec4ad61"></a>
  **Пример на LMX · `libssh2_sftp_shutdown`**

  Сверим ответ `sftp_shutdown` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\ssh\libssh2\sftp_shutdown(sftp)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sftp.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1129)

  Источник: [sftp.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1125) · [libssh2_sftp.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-224) · [Адаптер LMX: net.lm2:31567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31567)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_366f8f706ec4ad61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_shutdown](https://libssh2.org/libssh2_sftp_shutdown.html) · [Исходник C: libssh2_sftp.h:224 (libssh2: libssh2_sftp_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-224) · [Адаптер LMX: net.lm2:31567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31567)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — установленный SSH-сеанс, внутри которого создаётся подсистема SFTP.

- [`net\ssh\sftp_init`](../../docs/core_catalog/bindings/net.lm2#L31552)

  SFTP API

  **Фрагмент исходного примера:**

  ```c
          goto shutdown;
      }
  }

  fprintf(stderr, "libssh2_sftp_init().\n");
  sftp_session = libssh2_sftp_init(session);

  if(!sftp_session) {
      fprintf(stderr, "Unable to init SFTP session\n");
      goto shutdown;
  }

  fprintf(stderr, "libssh2_sftp_open().\n");
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_sftp_init`](../../docs/core_catalog/bindings/net.lm2#L31552):**

  ```lm2
  net\ssh\libssh2\sftp_init(input_session)
  ```

  <a id="worked-capi_dcb0478dd26d6763"></a>
  **Пример на LMX · `libssh2_sftp_init`**

  Сохраним адрес, возвращённый `sftp_init`, и проверим его перед обращением к данным.

  ```lm2
  @net\ssh\libssh2\LIBSSH2_SFTP: address := net\ssh\libssh2\sftp_init(session)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_sftp_init Запуск сеанса SFTP

  </details>

  **Реализация C:** [sftp.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1034)

  Источник: [sftp.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1031) · [libssh2_sftp.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-222) · [Адаптер LMX: net.lm2:31546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31546)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_dcb0478dd26d6763).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_init](https://libssh2.org/libssh2_sftp_init.html) · [Исходник C: libssh2_sftp.h:223 (libssh2: libssh2_sftp_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=ru#line-223) · [Адаптер LMX: net.lm2:31546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31546)

<a id="purpose-resources"></a>
## Настройка, ресурсы и диагностика

Настройки определяют режим работы; коды и тексты ошибок описывают исход операций сеанса.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `banner`, `flags`, `req_version_num` | session выбирает сеанс; banner задаёт приветствие. flags управляет глобальной инициализацией, req_version_num — минимальная версия, запрашиваемая у version. |
| `src`, `src_len`, `dest`, `dest_len`, `ptr` | Base64_decode читает src_len байтов и возвращает выделенные байты через dest и длину через dest_len. Libssh2_free освобождает ptr соответствующего сеанса. |
| `fds`, `nfds`, `timeout` | Poll проверяет nfds дескрипторов fds; timeout ограничивает ожидание в миллисекундах. |
| `data`, `data_len`, `sig`, `sig_len`, `abstract` | Подпись security key читает data_len байтов data, использует состояние abstract и возвращает подпись и её длину через sig/sig_len. |
| `bitmask`, `context`, `callback` | bitmask выбирает категории трассировки; callback получает сообщения и пользовательский context. |

- [`net\ssh\banner_set`](../../docs/core_catalog/bindings/help/systems_libssh2.md#method-capi_cdf0133956abeb3e)

  libssh2_banner_set Установить локальный баннер. устаревший VERSION

  **Форма вызова `libssh2_banner_set`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [session.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-426)

  Источник: [session.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-422) · [libssh2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-666) · [Описание LMX: systems_libssh2.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_cdf0133956abeb3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_banner_set](https://libssh2.org/libssh2_banner_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\base64_decode`](../../docs/core_catalog/bindings/net.lm2#L30979)

  устарел

  **Форма вызова [`libssh2_base64_decode`](../../docs/core_catalog/bindings/net.lm2#L30979):**

  ```lm2
  net\ssh\libssh2\base64_decode(input_session input_dest input_dest_len input_src input_src_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  libssh2_base64_decode

  Унаследованная общественная function. устарел.

  </details>

  **Реализация C:** [misc.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-361)

  Источник: [misc.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-356) · [libssh2.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1070) · [Адаптер LMX: net.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30965)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_cf3ddf31bace3461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_base64_decode](https://libssh2.org/libssh2_base64_decode.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L31304)

  **Форма вызова [`libssh2_crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L31304):**

  ```lm2
  net\ssh\libssh2\crypto_engine()
  ```

  **Реализация C:** [version.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=ru#line-51)

  Источник: [libssh2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1088) · [Адаптер LMX: net.lm2:31299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31299)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d2ae6c00b02086bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_crypto_engine](https://libssh2.org/libssh2_crypto_engine.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\exit`](../../docs/core_catalog/bindings/net.lm2#L31312)

  libssh2_exit()

  **Фрагмент исходного примера:**

  ```c
          LIBSSH2_SOCKET_CLOSE(sock);
      }

      fprintf(stderr, "all done\n");

      libssh2_exit();

  #ifdef _WIN32
      WSACleanup();
  #endif

      return 0;
  }
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_exit`](../../docs/core_catalog/bindings/net.lm2#L31312):**

  ```lm2
  net\ssh\libssh2\exit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выйдите из function libssh2 и освободите всю внутреннюю memory.

  </details>

  **Реализация C:** [global.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=ru#line-60)

  Источник: [libssh2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:31307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31307) · [libssh2.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-621) · [Адаптер LMX: net.lm2:31307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-31307)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_1b35217636878d6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_exit](https://libssh2.org/libssh2_exit.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\free`](../../docs/core_catalog/bindings/net.lm2#L30903)

  libssh2_free()

  **Форма вызова [`libssh2_free`](../../docs/core_catalog/bindings/net.lm2#L30903):**

  ```lm2
  net\ssh\libssh2\free(input_session input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободить memory, выделенную предыдущим вызовом function libssh2.

  ---- Конец кодировки Base64 ----

  </details>

  **Реализация C:** [misc.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-512)

  Источник: [misc.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-509) · [libssh2.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:30896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30896)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_09cc2e799c91c792).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_free](https://libssh2.org/libssh2_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\init`](../../docs/core_catalog/bindings/net.lm2#L29746)

  libssh2_init()

  **Фрагмент исходного примера:**

  ```c
  }
  if(argc > 4) {
      sftppath = argv[4];
  }

  rc = libssh2_init(0);
  if(rc) {
      fprintf(stderr, "libssh2 initialization failed (%d)\n", rc);
      return 1;
  }

  /*
   * The application code is responsible for creating the socket
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_init`](../../docs/core_catalog/bindings/net.lm2#L29746):**

  ```lm2
  net\ssh\libssh2\init(input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте function libssh2.  Обычно это инициализирует криптобиблиотеку.  Он использует глобальное состояние и не является thread-safe — вы должны убедиться, что эта function не вызывается одновременно.

  flag могут быть:
  0: Обычная инициализация LIBSSH2_INIT_NO_CRYPTO: Не инициализировать криптобиблиотеку (т.
  OPENSSL_add_cipher_algoritms() для OpenSSL

  Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

  </details>

  **Реализация C:** [global.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=ru#line-47)

  Источник: [libssh2.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:29740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29740) · [libssh2.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-614) · [Адаптер LMX: net.lm2:29740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29740)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d2e2a72555aba9ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_init](https://libssh2.org/libssh2_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

  <a id="scenario-more_systems_ssh_known_host"></a>
  **Проверить ключ узла по списку known_hosts**

  Загрузим одну строку known_hosts с ключом Ed25519 для example.test. Проверка списка выполняется локально, без SSH-соединения.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_libssh2.lm2"

  MoreSystemsSshKnownHost:
      return: int
      run:
          []char: key := "AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g"
          []char: line := "example.test ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g"
          Standard\assert(net\ssh\libssh2\init(0) = 0)
          @net\ssh\libssh2\LIBSSH2_SESSION: session := SshNative\createSession()
          Standard\assert(session != 0)
          @net\ssh\libssh2\LIBSSH2_KNOWNHOSTS: hosts := net\ssh\libssh2\knownhost_init(session)
          Standard\assert(hosts != 0)
          Standard\assert(net\ssh\libssh2\knownhost_readline(hosts @line[0] Standard\strlen(@line[0]) SshNative\LIBSSH2_KNOWNHOST_FILE_OPENSSH()) = 0)
          int: flags := SshNative\LIBSSH2_KNOWNHOST_TYPE_PLAIN() | SshNative\LIBSSH2_KNOWNHOST_KEYENC_BASE64() | SshNative\LIBSSH2_KNOWNHOST_KEY_ED25519()
          Standard\assert(net\ssh\libssh2\knownhost_check(hosts "example.test" @key[0] Standard\strlen(@key[0]) flags 0) = SshNative\LIBSSH2_KNOWNHOST_CHECK_MATCH())
          Standard\assert(net\ssh\libssh2\knownhost_check(hosts "other.test" @key[0] Standard\strlen(@key[0]) flags 0) = SshNative\LIBSSH2_KNOWNHOST_CHECK_NOTFOUND())
          net\ssh\libssh2\knownhost_free(hosts)
          Standard\assert(net\ssh\libssh2\session_free(session) = 0)
          net\ssh\libssh2\exit()
          Standard\puts("known_hosts: example.test matches; other.test absent")
          return: 0
  ```

  Тот же узел и ключ дают совпадение, другое имя — отсутствие записи. Контейнер известных узлов освобождается перед сессией.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ssh_known_host.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ssh_known_host.lm3&lang=ru&ref=main#line-1)

- [`net\ssh\poll`](../../docs/core_catalog/bindings/net.lm2#L30390)

  libssh2_poll

  **Форма вызова [`libssh2_poll`](../../docs/core_catalog/bindings/net.lm2#L30390):**

  ```lm2
  net\ssh\libssh2\poll(input_fds input_nfds input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Опрос socket, каналов и прослушивателей на предмет активности

  </details>

  **Реализация C:** [session.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1596)

  Источник: [session.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1590) · [libssh2.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-820) · [Адаптер LMX: net.lm2:30379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30379)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_11a50de4e7a9fece).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_poll](https://libssh2.org/libssh2_poll.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\sign_sk`](../../docs/core_catalog/bindings/net.lm2#L30999)

  **Форма вызова [`libssh2_sign_sk`](../../docs/core_catalog/bindings/net.lm2#L30999):**

  ```lm2
  net\ssh\libssh2\sign_sk(input_session input_sig input_sig_len input_data input_data_len input_abstract)
  ```

  **Реализация C:** [userauth.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-903)

  Источник: [libssh2.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-442) · [Адаптер LMX: net.lm2:30984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30984)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_bab9f4e3f5f3c953).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sign_sk](https://libssh2.org/libssh2_sign_sk.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\trace`](../../docs/core_catalog/bindings/net.lm2#L30718)

  примечание примечание примечание libssh2_trace() не имеет function в сборках, которые не построены с включенной отладкой

  **Фрагмент исходного примера:**

  ```c
              fprintf(stderr, "Authentication by public key failed.\n");
              goto shutdown;
          }
      }
  #if 0
      libssh2_trace(session, LIBSSH2_TRACE_CONN);
  #endif
      fprintf(stderr, "libssh2_sftp_init().\n");
      do {
          sftp_session = libssh2_sftp_init(session);

          if(!sftp_session) {
              if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
  ```

  Используйте свой сервер SSH и допустимые для него данные входа. Проверьте команды и пути в исходнике и аргументах. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`libssh2_trace`](../../docs/core_catalog/bindings/net.lm2#L30718):**

  ```lm2
  net\ssh\libssh2\trace(input_session input_bitmask)
  ```

  **Реализация C — варианты исходников:** [misc.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-521) · [misc.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-603)

  Источник: [libssh2.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1487) · [Адаптер LMX: net.lm2:30710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30710) · [libssh2.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1491) · [Адаптер LMX: net.lm2:30710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30710)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_b2920da4f2ecf27d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_trace](https://libssh2.org/libssh2_trace.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L30917)

  **Форма вызова [`libssh2_trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L30917):**

  ```lm2
  net\ssh\libssh2\trace_sethandler(input_session input_context input_callback)
  ```

  **Реализация C — варианты исходников:** [misc.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-528) · [misc.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-611)

  Источник: [libssh2.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1506) · [Адаптер LMX: net.lm2:30908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30908)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_d3d7d932e64b5a15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_trace_sethandler](https://libssh2.org/libssh2_trace_sethandler.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

- [`net\ssh\version`](../../docs/core_catalog/bindings/net.lm2#L29755)

  **Форма вызова [`libssh2_version`](../../docs/core_catalog/bindings/net.lm2#L29755):**

  ```lm2
  net\ssh\libssh2\version(input_req_version_num)
  ```

  <a id="worked-capi_9de08b4af9d25c94"></a>
  **Пример на LMX · `libssh2_version`**

  Сохраним адрес, возвращённый `version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\ssh\libssh2\version(req_version_num)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [version.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=ru#line-43)

  Источник: [libssh2.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=ru#line-1076) · [Адаптер LMX: net.lm2:29750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29750)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libssh2.ru.md#method-capi_9de08b4af9d25c94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_version](https://libssh2.org/libssh2_version.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)

[Все группы операторов](../operators.ru.md)
