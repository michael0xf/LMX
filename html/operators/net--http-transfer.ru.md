# Передача данных и запросы

Передача данных и запросы — библиотеки Apache APR-util, libcurl и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Передача начинается с настройки URL, обработчиков данных и параметров запроса. Easy-интерфейс выполняет отдельную передачу; multi обслуживает несколько передач. После завершения получают код результата и сведения о соединении, затем освобождают его объекты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcurl | [Справка](../../docs/core_catalog/bindings/base_curl.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_curl.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L1934) | Передача по URL, вспомогательные операции протоколов и дескрипторы easy/multi. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19306) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L1007) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-http-transfer"></a>
## Передача данных и запросы

### Как узнать результат передачи

После передачи можно узнать, какой ответ пришёл от сервера, сколько байтов удалось получить и сколько времени это заняло. Передайте дескриптор операции `easy` и адрес переменной для ответа. Тип этой переменной зависит от вопроса. Например, код ответа записывается в `long`, а время в секундах — в `double`.

Адаптер сам выбирает параметр для `curl_easy_getinfo`. Сначала проверьте код возврата метода. Ноль означает, что удалось получить сведения о передаче. Сам HTTP-код, например 404, вы прочитаете в переменной по переданному адресу.

- [`net\curl\curl_easy_getinfo_certinfo`](../../docs/core_catalog/bindings/typed/curl.lm2#L440)

  Записывает указатель на сведения о сертификатах сервера. Сбор этих сведений включают до передачи с помощью CURLOPT_CERTINFO.

  **Форма вызова [`curl_easy_getinfo_certinfo`](../../docs/core_catalog/bindings/typed/curl.lm2#L440):**

  ```lm2
  net\curl\curl_easy_getinfo_certinfo(input_easy input_certificates)
  ```

  <a id="worked-capi_71867c21a4060fd2"></a>
  **Пример на LMX · `curl_easy_getinfo_certinfo`**

  Перед запросом HTTPS включим `CURLOPT_CERTINFO`. После передачи запросим сведения о цепочке сертификатов.

  ```lm2
  @net\curl\struct_curl_certinfo: chain
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_certinfo(easy, @chain)
  int: readable := status = 0 && chain != 0
  ```

  Если `readable` равно 1, можно прочитать число сертификатов в поле `num_of_certs`. Оно может быть нулевым. Память принадлежит libcurl.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_71867c21a4060fd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_size_download_t`](../../docs/core_catalog/bindings/typed/curl.lm2#L448)

  Записывает размер загруженных данных в байтах без заголовков.

  **Форма вызова [`curl_easy_getinfo_size_download_t`](../../docs/core_catalog/bindings/typed/curl.lm2#L448):**

  ```lm2
  net\curl\curl_easy_getinfo_size_download_t(input_easy input_bytes)
  ```

  <a id="worked-capi_46f10466f2814998"></a>
  **Пример на LMX · `curl_easy_getinfo_size_download_t`**

  Сверим размер загруженных данных с ожидаемыми 4096 байтами. Информацию берём из easy после передачи.

  ```lm2
  net\curl\curl_off_t: bytes := 0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_size_download_t(easy, @bytes)
  int: completeLength := status = 0 && bytes = 4096
  ```

  Условие истинно, только если размер прочитан и равен 4096. Заголовки в это число не входят.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_46f10466f2814998).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_cookielist`](../../docs/core_catalog/bindings/typed/curl.lm2#L456)

  Возвращает через cookies список известных файлов cookie. Получатель освобождает список вызовом curl_slist_free_all.

  **Форма вызова [`curl_easy_getinfo_cookielist`](../../docs/core_catalog/bindings/typed/curl.lm2#L456):**

  ```lm2
  net\curl\curl_easy_getinfo_cookielist(input_easy input_cookies)
  ```

  <a id="worked-capi_5bd8bd198bc578b7"></a>
  **Пример на LMX · `curl_easy_getinfo_cookielist`**

  Узнаем, сохранила ли библиотека хотя бы один файл cookie. Для этого получим копию списка.

  ```lm2
  @net\curl\struct_curl_slist: cookies
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_cookielist(easy, @cookies)
  int: hasCookies := status = 0 && cookies != 0
  if: hasCookies
      net\curl\curl_slist_free_all(cookies)
  ```

  Когда список пуст, `hasCookies` равно 0. Полученный непустой список можно освободить сразу после проверки.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5bd8bd198bc578b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_activesocket`](../../docs/core_catalog/bindings/typed/curl.lm2#L464)

  Записывает активный сокет соединения или CURL_SOCKET_BAD, если сокета нет.

  **Форма вызова [`curl_easy_getinfo_activesocket`](../../docs/core_catalog/bindings/typed/curl.lm2#L464):**

  ```lm2
  net\curl\curl_easy_getinfo_activesocket(input_easy input_socket)
  ```

  <a id="worked-capi_041bb469d3981de5"></a>
  **Пример на LMX · `curl_easy_getinfo_activesocket`**

  После передачи проверим, есть ли у соединения активный сокет.

  ```lm2
  net\curl\curl_socket_t: socket
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_activesocket(easy, @socket)
  int: connected := status = 0 && socket != CurlNative\CURL_SOCKET_BAD()
  ```

  Даже при успешном запросе libcurl может вернуть `CURL_SOCKET_BAD`. Тогда у цикла событий нет сокета для наблюдения.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_041bb469d3981de5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_tls_ssl_ptr`](../../docs/core_catalog/bindings/typed/curl.lm2#L472)

  Даёт приложению доступ к сведениям о текущем сеансе TLS. Указатель принадлежит libcurl.

  **Форма вызова [`curl_easy_getinfo_tls_ssl_ptr`](../../docs/core_catalog/bindings/typed/curl.lm2#L472):**

  ```lm2
  net\curl\curl_easy_getinfo_tls_ssl_ptr(input_easy input_session)
  ```

  <a id="worked-capi_1c543750085015d0"></a>
  **Пример на LMX · `curl_easy_getinfo_tls_ssl_ptr`**

  Во время передачи по HTTPS запросим сведения о реализации TLS.

  ```lm2
  @net\curl\struct_curl_tlssessioninfo: session
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_tls_ssl_ptr(easy, @session)
  int: hasInfo := status = 0 && session != 0
  ```

  Если `hasInfo` равно 1, можно проверить поле `internals`. Оно бывает пустым. Указатель на сведения принадлежит libcurl и нужен лишь на время чтения.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1c543750085015d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_total_time`](../../docs/core_catalog/bindings/typed/curl.lm2#L480)

  Записывает общую длительность последней передачи в секундах, включая установление соединения.

  **Форма вызова [`curl_easy_getinfo_total_time`](../../docs/core_catalog/bindings/typed/curl.lm2#L480):**

  ```lm2
  net\curl\curl_easy_getinfo_total_time(input_easy input_seconds)
  ```

  <a id="worked-capi_24ad6ec9182dd704"></a>
  **Пример на LMX · `curl_easy_getinfo_total_time`**

  Сколько заняла последняя передача по дескриптору easy? Найдём передачи дольше четверти секунды.

  ```lm2
  double: seconds := 0.0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_total_time(easy, @seconds)
  int: slow := status = 0 && seconds > 0.25
  ```

  Длительность 0,30 секунды превысит порог, а ровно 0,25 секунды ещё укладывается в него.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_24ad6ec9182dd704).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_response_code`](../../docs/core_catalog/bindings/typed/curl.lm2#L488)

  Записывает последний код ответа сервера. Если ответа ещё не было, в поле будет 0.

  **Форма вызова [`curl_easy_getinfo_response_code`](../../docs/core_catalog/bindings/typed/curl.lm2#L488):**

  ```lm2
  net\curl\curl_easy_getinfo_response_code(input_easy input_status)
  ```

  <a id="worked-capi_cf6f10ba3fefb776"></a>
  **Пример на LMX · `curl_easy_getinfo_response_code`**

  После HTTP-запроса проверим, вернул ли сервер код 404. Дескриптор easy хранит сведения о последней передаче.

  ```lm2
  long: response := 0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_response_code(easy, @response)
  int: notFound := status = 0 && response = 404
  ```

  Значение 0 в status подтверждает, что код ответа прочитан. Только после этого проверяем сам ответ сервера.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cf6f10ba3fefb776).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_effective_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L496)

  Записывает указатель на адрес последнего запроса с учётом перенаправлений. Строка принадлежит libcurl.

  **Форма вызова [`curl_easy_getinfo_effective_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L496):**

  ```lm2
  net\curl\curl_easy_getinfo_effective_url(input_easy input_url)
  ```

  <a id="worked-capi_7b203014f78d8912"></a>
  **Пример на LMX · `curl_easy_getinfo_effective_url`**

  После перенаправления с `/old` на `/new` получим итоговый адрес запроса.

  ```lm2
  @char: finalUrl
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_effective_url(easy, @finalUrl)
  int: canRead := status = 0 && finalUrl != 0
  ```

  Если `canRead` равно 1, `finalUrl` указывает на строку с полным адресом. Скопируйте строку, если она понадобится после удаления дескриптора.

  **Реализация C** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7b203014f78d8912).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

### Как настроить передачу

Сначала задайте адрес и время ожидания. Для каждой настройки есть метод, который передаёт в libcurl нужную константу вместе со значением подходящего типа. Методы `curl_easy_setopt_*` настраивают одну передачу, а `curl_multi_setopt_*` — группу передач.

Если библиотека должна вызвать ваш код, передайте ей функцию-обработчик. Например, `curl_easy_setopt_writefunction` выбирает функцию, которая принимает очередную часть ответа. Через `curl_easy_setopt_writedata` ей можно передать адрес объекта, куда она складывает данные.

- [`net\curl\curl_easy_setopt_share`](../../docs/core_catalog/bindings/typed/curl.lm2#L504)

  Подключает общие данные к передаче. Один объект CURLSH может обслуживать несколько передач.

  **Форма вызова [`curl_easy_setopt_share`](../../docs/core_catalog/bindings/typed/curl.lm2#L504):**

  ```lm2
  net\curl\curl_easy_setopt_share(input_easy input_share)
  ```

  <a id="worked-capi_02e8c04c6270368e"></a>
  **Пример на LMX · `curl_easy_setopt_share`**

  Подключим к передаче объект `share` с общим кешем DNS.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_share(easy share)
  int: sharedDns := status = 0
  ```

  Другие передачи с тем же объектом смогут повторно использовать записи кеша. Перед удалением объекта отсоедините все дескрипторы.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_02e8c04c6270368e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_stderr`](../../docs/core_catalog/bindings/typed/curl.lm2#L512)

  Направляет диагностические сообщения libcurl в открытый поток.

  **Форма вызова [`curl_easy_setopt_stderr`](../../docs/core_catalog/bindings/typed/curl.lm2#L512):**

  ```lm2
  net\curl\curl_easy_setopt_stderr(input_easy input_stream)
  ```

  <a id="worked-capi_a73dcead24380559"></a>
  **Пример на LMX · `curl_easy_setopt_stderr`**

  Подготовим открытый поток `stream` для записи диагностики в файл.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_stderr(easy stream)
  int: logSelected := status = 0
  ```

  При включённом подробном выводе сообщения попадут в указанный поток. Оставьте его открытым до конца вывода.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a73dcead24380559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_writedata`](../../docs/core_catalog/bindings/typed/curl.lm2#L520)

  Передаёт обработчику записи данные приложения. Контекст должен существовать, пока возможен вызов обработчика.

  **Форма вызова [`curl_easy_setopt_writedata`](../../docs/core_catalog/bindings/typed/curl.lm2#L520):**

  ```lm2
  net\curl\curl_easy_setopt_writedata(input_easy input_context)
  ```

  <a id="worked-capi_39d6a2a49c67622e"></a>
  **Пример на LMX · `curl_easy_setopt_writedata`**

  Пусть установленный обработчик записи прибавляет размер каждого блока к счётчику. Передадим ему адрес `received` через дескриптор передачи.

  ```lm2
  size_t: received := 0
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_writedata(easy, @received)
  ```

  После двух блоков по 512 байт счётчик станет равен 1024. Он должен оставаться доступным при каждом вызове обработчика.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_39d6a2a49c67622e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_chunk_bgn_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L528)

  Назначает обработчик начала передачи отдельного файла при выборе файлов по шаблону.

  **Форма вызова [`curl_easy_setopt_chunk_bgn_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L528):**

  ```lm2
  net\curl\curl_easy_setopt_chunk_bgn_function(input_easy input_onBegin)
  ```

  <a id="worked-capi_2586e6260bf390c4"></a>
  **Пример на LMX · `curl_easy_setopt_chunk_bgn_function`**

  При загрузке файлов по маске поручим `onBegin` проверять размер каждого файла до чтения.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_bgn_function(easy onBegin)
  int: filterReady := status = 0
  ```

  Для слишком большого файла обработчик может вернуть `CURL_CHUNK_BGN_FUNC_SKIP`. Тогда загрузка перейдёт к следующему файлу.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2586e6260bf390c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_chunk_end_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L536)

  Назначает обработчик завершения передачи отдельного файла при выборе файлов по шаблону.

  **Форма вызова [`curl_easy_setopt_chunk_end_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L536):**

  ```lm2
  net\curl\curl_easy_setopt_chunk_end_function(input_easy input_onEnd)
  ```

  <a id="worked-capi_62f13ac2eff6708f"></a>
  **Пример на LMX · `curl_easy_setopt_chunk_end_function`**

  При загрузке нескольких файлов по маске поручим `onEnd` закрывать текущий выходной файл.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_end_function(easy onEnd)
  int: finishReady := status = 0
  ```

  После успешной обработки очередного файла `onEnd` возвращает `CURL_CHUNK_END_FUNC_OK`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_62f13ac2eff6708f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_closesocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L544)

  Поручает приложению закрывать сокеты, которые больше не нужны libcurl.

  **Форма вызова [`curl_easy_setopt_closesocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L544):**

  ```lm2
  net\curl\curl_easy_setopt_closesocketfunction(input_easy input_closeSocket)
  ```

  <a id="worked-capi_e42afc6b152f409e"></a>
  **Пример на LMX · `curl_easy_setopt_closesocketfunction`**

  У приложения есть список открытых сокетов. Поручим `closeSocket` убирать из него закрываемые сокеты.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_closesocketfunction(easy closeSocket)
  int: closeReady := status = 0
  ```

  Обработчик должен закрыть сам сокет и удалить запись. При успешном закрытии он возвращает 0.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e42afc6b152f409e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_conv_from_network_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L552)

  Передаёт старый обработчик преобразования сетевой кодировки. Эта версия libcurl возвращает CURLE_UNKNOWN_OPTION для данного параметра.

  **Форма вызова [`curl_easy_setopt_conv_from_network_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L552):**

  ```lm2
  net\curl\curl_easy_setopt_conv_from_network_function(input_easy input_convert)
  ```

  <a id="worked-capi_92b588d04ba30ab4"></a>
  **Пример на LMX · `curl_easy_setopt_conv_from_network_function`**

  Проверим, поддерживает ли библиотека старый обработчик `convert` для перекодировки входящих данных.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_conv_from_network_function(easy convert)
  int: unsupported := status = CurlNative\CURLE_UNKNOWN_OPTION()
  ```

  Здесь библиотека возвращает `CURLE_UNKNOWN_OPTION`. Поэтому приложение должно само преобразовать полученные байты.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92b588d04ba30ab4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_stream_depends`](../../docs/core_catalog/bindings/typed/curl.lm2#L559)

  Передаёт прежнюю зависимость потока от другой передачи. В этой версии libcurl параметр принимается без изменения приоритета.

  **Форма вызова [`curl_easy_setopt_stream_depends`](../../docs/core_catalog/bindings/typed/curl.lm2#L559):**

  ```lm2
  net\curl\curl_easy_setopt_stream_depends(input_easy input_parentTransfer)
  ```

  <a id="worked-capi_4abbf7a853f41760"></a>
  **Пример на LMX · `curl_easy_setopt_stream_depends`**

  Старый клиент связывает загрузку картинки с передачей страницы `parentTransfer`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_stream_depends(easy parentTransfer)
  int: accepted := status = 0
  ```

  Библиотека принимает этот параметр для совместимости. Значение `accepted = 1` ничего не говорит о том, какой запрос завершится первым.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4abbf7a853f41760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_httppost`](../../docs/core_catalog/bindings/typed/curl.lm2#L567)

  Задаёт составную HTTP-форму старого формата. Для формы curl_mime служит CURLOPT_MIMEPOST.

  **Форма вызова [`curl_easy_setopt_httppost`](../../docs/core_catalog/bindings/typed/curl.lm2#L567):**

  ```lm2
  net\curl\curl_easy_setopt_httppost(input_easy input_form)
  ```

  <a id="worked-capi_ad73eb4bd142e7b3"></a>
  **Пример на LMX · `curl_easy_setopt_httppost`**

  В старом клиенте `form` указывает на готовый список полей `curl_httppost`. Подключим его к запросу.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_httppost(easy form)
  int: attached := status = 0
  ```

  Сохраните список до конца передачи. Для новых форм используйте `curl_easy_setopt_mimepost` с объектом `curl_mime`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ad73eb4bd142e7b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_mimepost`](../../docs/core_catalog/bindings/typed/curl.lm2#L575)

  Задаёт части MIME-сообщения для отправки. Форма должна существовать до конца передачи.

  **Форма вызова [`curl_easy_setopt_mimepost`](../../docs/core_catalog/bindings/typed/curl.lm2#L575):**

  ```lm2
  net\curl\curl_easy_setopt_mimepost(input_easy input_form)
  ```

  <a id="worked-capi_7c8e58db67765ab8"></a>
  **Пример на LMX · `curl_easy_setopt_mimepost`**

  К отчёту приложим фотографию. Пусть `form` уже содержит две части MIME, текст и файл изображения.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_mimepost(easy form)
  int: attached := status = 0
  ```

  Код 0 подтверждает, что форма подключена. Обе части уйдут при запуске передачи. До её завершения форму нужно сохранить.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7c8e58db67765ab8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_infilesize_large`](../../docs/core_catalog/bindings/typed/curl.lm2#L583)

  Сообщает размер отправляемого файла в байтах. Тип curl_off_t позволяет задавать размер большого файла.

  **Форма вызова [`curl_easy_setopt_infilesize_large`](../../docs/core_catalog/bindings/typed/curl.lm2#L583):**

  ```lm2
  net\curl\curl_easy_setopt_infilesize_large(input_easy input_bytes)
  ```

  <a id="worked-capi_cb22c5eb1211a1a3"></a>
  **Пример на LMX · `curl_easy_setopt_infilesize_large`**

  Перед отправкой файла зададим его размер в дескрипторе easy. В файле ровно 8 МиБ.

  ```lm2
  net\curl\curl_off_t: bytes := 8388608
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_infilesize_large(easy bytes)
  int: sizeSet := status = 0
  ```

  В одном мебибайте 1 048 576 байт. Передаём размер 8 388 608 байт, а сами данные позднее читает обработчик.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cb22c5eb1211a1a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_httpheader`](../../docs/core_catalog/bindings/typed/curl.lm2#L591)

  Задаёт список HTTP-заголовков запроса. Список должен существовать, пока он используется для передачи.

  **Форма вызова [`curl_easy_setopt_httpheader`](../../docs/core_catalog/bindings/typed/curl.lm2#L591):**

  ```lm2
  net\curl\curl_easy_setopt_httpheader(input_easy input_headers)
  ```

  <a id="worked-capi_cd8c5be376c57fe5"></a>
  **Пример на LMX · `curl_easy_setopt_httpheader`**

  Список headers содержит заголовок Accept для запроса JSON. Подключим этот список к дескриптору easy.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_httpheader(easy headers)
  int: attached := status = 0
  ```

  Код 0 означает, что список подключён. Сохраните его, пока libcurl использует эти заголовки.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cd8c5be376c57fe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_curlu`](../../docs/core_catalog/bindings/typed/curl.lm2#L599)

  Задаёт адрес запроса в виде заранее заполненного объекта CURLU.

  **Форма вызова [`curl_easy_setopt_curlu`](../../docs/core_catalog/bindings/typed/curl.lm2#L599):**

  ```lm2
  net\curl\curl_easy_setopt_curlu(input_easy input_address)
  ```

  <a id="worked-capi_1faa1ea1b41eda07"></a>
  **Пример на LMX · `curl_easy_setopt_curlu`**

  Приложение уже собрало адрес из имени узла и пути в объекте `address` типа `CURLU`. Передадим этот объект целиком.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_curlu(easy address)
  int: targetSet := status = 0
  ```

  При следующем запросе libcurl возьмёт адрес из объекта. Сохраните его до окончания передачи.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1faa1ea1b41eda07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_debugfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L607)

  Направляет подробные диагностические сообщения обработчику приложения при включённом режиме CURLOPT_VERBOSE.

  **Форма вызова [`curl_easy_setopt_debugfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L607):**

  ```lm2
  net\curl\curl_easy_setopt_debugfunction(input_easy input_onDebug)
  ```

  <a id="worked-capi_dddcfdf81bdd6edd"></a>
  **Пример на LMX · `curl_easy_setopt_debugfunction`**

  В режиме `CURLOPT_VERBOSE` поручим `onDebug` считать полученные заголовки ответа.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_debugfunction(easy onDebug)
  int: traceReady := status = 0
  ```

  Обработчик может отбирать сообщения `CURLINFO_HEADER_IN` по типу. Длину данных он получает отдельным аргументом.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_dddcfdf81bdd6edd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_errorbuffer`](../../docs/core_catalog/bindings/typed/curl.lm2#L615)

  Задаёт буфер для текста ошибки. Выделите не меньше CURL_ERROR_SIZE байт и сохраняйте буфер до отключения или очистки дескриптора.

  **Форма вызова [`curl_easy_setopt_errorbuffer`](../../docs/core_catalog/bindings/typed/curl.lm2#L615):**

  ```lm2
  net\curl\curl_easy_setopt_errorbuffer(input_easy input_buffer)
  ```

  <a id="worked-capi_2c770dc064774799"></a>
  **Пример на LMX · `curl_easy_setopt_errorbuffer`**

  Зарезервируем для пояснения к ошибке 256 байтов. Таков размер `CURL_ERROR_SIZE` в заголовке библиотеки.

  ```lm2
  [256]char: message
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_errorbuffer(easy, @message[0])
  int: attached := status = 0
  ```

  При `attached = 1` оставьте буфер доступным до отключения или удаления дескриптора. После ошибки прочитайте сообщение, если в нём есть текст.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2c770dc064774799).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_fnmatch_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L623)

  Задаёт правило сравнения имени файла с шаблоном при выборе файлов для передачи.

  **Форма вызова [`curl_easy_setopt_fnmatch_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L623):**

  ```lm2
  net\curl\curl_easy_setopt_fnmatch_function(input_easy input_match)
  ```

  <a id="worked-capi_d1a8d3c433beab28"></a>
  **Пример на LMX · `curl_easy_setopt_fnmatch_function`**

  При загрузке по маске `*.csv` поручим `match` считать расширения `csv` и `CSV` равнозначными.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_fnmatch_function(easy match)
  int: matcherReady := status = 0
  ```

  Для имени `table.CSV` такой обработчик возвращает `CURL_FNMATCHFUNC_MATCH`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d1a8d3c433beab28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_hstsreadfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L631)

  Сообщает libcurl, как читать по одной записи из сохранённых правил обязательного использования HTTPS.

  **Форма вызова [`curl_easy_setopt_hstsreadfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L631):**

  ```lm2
  net\curl\curl_easy_setopt_hstsreadfunction(input_easy input_readEntry)
  ```

  <a id="worked-capi_e183e38a563c16a1"></a>
  **Пример на LMX · `curl_easy_setopt_hstsreadfunction`**

  Включим в клиенте HSTS, то есть обязательное использование HTTPS для известных узлов. Поручим `readEntry` читать сохранённые правила.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstsreadfunction(easy readEntry)
  int: readerReady := status = 0
  ```

  Обработчик передаёт по одной записи за вызов. Когда записи закончатся, он возвращает `CURLSTS_DONE`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e183e38a563c16a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_hstswritefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L639)

  Назначает обработчик для сохранения правил обязательного использования HTTPS из кеша libcurl.

  **Форма вызова [`curl_easy_setopt_hstswritefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L639):**

  ```lm2
  net\curl\curl_easy_setopt_hstswritefunction(input_easy input_writeEntry)
  ```

  <a id="worked-capi_42f6fb76f9a66ed1"></a>
  **Пример на LMX · `curl_easy_setopt_hstswritefunction`**

  При сохранении правил HSTS поручим `writeEntry` записывать имя узла и срок действия требования HTTPS.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstswritefunction(easy writeEntry)
  int: writerReady := status = 0
  ```

  Библиотека передаёт по одной записи. Для её хранения после возврата из обработчика скопируйте нужные поля.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_42f6fb76f9a66ed1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_interleavefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L647)

  Передаёт приложению блоки RTP, которые приходят по тому же соединению, что и команды RTSP.

  **Форма вызова [`curl_easy_setopt_interleavefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L647):**

  ```lm2
  net\curl\curl_easy_setopt_interleavefunction(input_easy input_receiveFrame)
  ```

  <a id="worked-capi_b62388d25c4691ec"></a>
  **Пример на LMX · `curl_easy_setopt_interleavefunction`**

  Камера отправляет медиаданные RTP по тому же соединению, что и команды RTSP. Передадим эти данные обработчику `receiveFrame`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_interleavefunction(easy receiveFrame)
  int: receiverReady := status = 0
  ```

  Обработчик получает блок вместе с заголовком канала и возвращает число принятых байтов.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b62388d25c4691ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ioctlfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L655)

  Назначает обработчик старых команд управления вводом и выводом. Для перемотки источника служит CURLOPT_SEEKFUNCTION.

  **Форма вызова [`curl_easy_setopt_ioctlfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L655):**

  ```lm2
  net\curl\curl_easy_setopt_ioctlfunction(input_easy input_onControl)
  ```

  <a id="worked-capi_eb3aaa15c7b77d2b"></a>
  **Пример на LMX · `curl_easy_setopt_ioctlfunction`**

  Старый клиент повторно отправляет файл после перенаправления. Поручим `onControl` возвращать чтение к началу файла.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ioctlfunction(easy onControl)
  int: controlReady := status = 0
  ```

  Команда `CURLIOCMD_RESTARTREAD` означает повторное чтение. В новом клиенте для перемещения по файлу подходит `curl_easy_setopt_seekfunction`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_eb3aaa15c7b77d2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_timeout_ms`](../../docs/core_catalog/bindings/typed/curl.lm2#L663)

  Ограничивает общую длительность передачи в миллисекундах. Ноль снимает это ограничение.

  **Форма вызова [`curl_easy_setopt_timeout_ms`](../../docs/core_catalog/bindings/typed/curl.lm2#L663):**

  ```lm2
  net\curl\curl_easy_setopt_timeout_ms(input_easy input_milliseconds)
  ```

  <a id="worked-capi_4917216838ac4ff3"></a>
  **Пример на LMX · `curl_easy_setopt_timeout_ms`**

  Для следующего запроса через easy отведём полторы секунды вместе с установлением соединения.

  ```lm2
  long: milliseconds := 1500
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_timeout_ms(easy milliseconds)
  int: configured := status = 0
  ```

  Ограничение задаётся в миллисекундах. Нулевой код означает, что libcurl приняла настройку.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4917216838ac4ff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_opensocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L671)

  Поручает приложению создать сокет для соединения с указанным адресом.

  **Форма вызова [`curl_easy_setopt_opensocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L671):**

  ```lm2
  net\curl\curl_easy_setopt_opensocketfunction(input_easy input_openSocket)
  ```

  <a id="worked-capi_b9f3ab5aa48bb728"></a>
  **Пример на LMX · `curl_easy_setopt_opensocketfunction`**

  Поручим `openSocket` создавать сокеты и записывать их номера в журнал приложения.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_opensocketfunction(easy openSocket)
  int: openerReady := status = 0
  ```

  Обработчик возвращает новый дескриптор. Если создать сокет не удалось, он возвращает `CURL_SOCKET_BAD`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b9f3ab5aa48bb728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_postfields`](../../docs/core_catalog/bindings/typed/curl.lm2#L679)

  Передаёт тело POST-запроса без копирования. Буфер хранится до конца передачи. Для двоичных данных длина задаётся отдельно.

  **Форма вызова [`curl_easy_setopt_postfields`](../../docs/core_catalog/bindings/typed/curl.lm2#L679):**

  ```lm2
  net\curl\curl_easy_setopt_postfields(input_easy input_body)
  ```

  <a id="worked-capi_df65aac35b6dd71d"></a>
  **Пример на LMX · `curl_easy_setopt_postfields`**

  Пусть `body` указывает на строку C `page=2&limit=10` с завершающим нулём. Передадим её в теле запроса POST.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_postfields(easy body)
  int: bodySet := status = 0
  ```

  Библиотека сохраняет указатель. Храните эти байты без изменений до конца передачи.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_df65aac35b6dd71d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_prereqfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L687)

  Вызывает обработчик после установления соединения, перед отправкой запроса.

  **Форма вызова [`curl_easy_setopt_prereqfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L687):**

  ```lm2
  net\curl\curl_easy_setopt_prereqfunction(input_easy input_beforeRequest)
  ```

  <a id="worked-capi_851ec29a8dbf6da2"></a>
  **Пример на LMX · `curl_easy_setopt_prereqfunction`**

  Клиент записывает адрес узла после установления соединения. Подключим `beforeRequest` для этого шага.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_prereqfunction(easy beforeRequest)
  int: checkReady := status = 0
  ```

  К моменту вызова адрес уже известен. Сам запрос будет отправлен после возврата `CURL_PREREQFUNC_OK`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_851ec29a8dbf6da2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_progressfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L695)

  Подключает прежний обработчик хода передачи с числами double. Для целых счётчиков служит CURLOPT_XFERINFOFUNCTION.

  **Форма вызова [`curl_easy_setopt_progressfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L695):**

  ```lm2
  net\curl\curl_easy_setopt_progressfunction(input_easy input_onProgress)
  ```

  <a id="worked-capi_f8c099c40fe319ba"></a>
  **Пример на LMX · `curl_easy_setopt_progressfunction`**

  В старом интерфейсе индикатор загрузки `onProgress` получает числа типа `double`. Подключим его при отключённом `CURLOPT_NOPROGRESS`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_progressfunction(easy onProgress)
  int: progressReady := status = 0
  ```

  Если полный размер ещё неизвестен, показывайте только число принятых байтов. Для целочисленных счётчиков есть `curl_easy_setopt_xferinfofunction`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f8c099c40fe319ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_readfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L703)

  Назначает обработчик, который заполняет буфер данными для отправки.

  **Форма вызова [`curl_easy_setopt_readfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L703):**

  ```lm2
  net\curl\curl_easy_setopt_readfunction(input_easy input_readBody)
  ```

  <a id="worked-capi_a84a3d416eff9faa"></a>
  **Пример на LMX · `curl_easy_setopt_readfunction`**

  Файл нужно передать частями. Поручим `readBody` читать очередную порцию в буфер libcurl.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_readfunction(easy readBody)
  int: readerReady := status = 0
  ```

  Обработчик возвращает число записанных в буфер байтов. Нуль сообщает, что данных больше нет.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a84a3d416eff9faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_resolver_start_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L711)

  Назначает обработчик, который вызывается перед разрешением имени узла в сетевой адрес.

  **Форма вызова [`curl_easy_setopt_resolver_start_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L711):**

  ```lm2
  net\curl\curl_easy_setopt_resolver_start_function(input_easy input_beforeResolve)
  ```

  <a id="worked-capi_bb21757badaa54e4"></a>
  **Пример на LMX · `curl_easy_setopt_resolver_start_function`**

  Перед поиском сетевого адреса узла запомним время в обработчике `beforeResolve`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_resolver_start_function(easy beforeResolve)
  int: clockReady := status = 0
  ```

  Отметка времени появится, когда libcurl начнёт разрешать имя. Для готовой записи из кеша новый поиск может не понадобиться.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bb21757badaa54e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_seekfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L719)

  Позволяет libcurl перемещаться по источнику данных при повторной отправке.

  **Форма вызова [`curl_easy_setopt_seekfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L719):**

  ```lm2
  net\curl\curl_easy_setopt_seekfunction(input_easy input_seek)
  ```

  <a id="worked-capi_f66d72a3126c2e4c"></a>
  **Пример на LMX · `curl_easy_setopt_seekfunction`**

  При повторной отправке файла библиотеке может потребоваться начало уже прочитанных данных. Подключим `seek` для перемещения по файлу.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_seekfunction(easy seek)
  int: seekReady := status = 0
  ```

  При успешном переходе на запрошенную позицию обработчик возвращает `CURL_SEEKFUNC_OK`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f66d72a3126c2e4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_sockoptfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L727)

  Вызывает обработчик настройки сокета после его создания, до установления соединения.

  **Форма вызова [`curl_easy_setopt_sockoptfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L727):**

  ```lm2
  net\curl\curl_easy_setopt_sockoptfunction(input_easy input_configureSocket)
  ```

  <a id="worked-capi_fff172a9e68896d7"></a>
  **Пример на LMX · `curl_easy_setopt_sockoptfunction`**

  Пусть приложение задаёт размер буфера сокета перед соединением. Поручим это `configureSocket`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_sockoptfunction(easy configureSocket)
  int: setupReady := status = 0
  ```

  По завершении настройки обработчик возвращает `CURL_SOCKOPT_OK`. Дескриптор сокета ему передаёт libcurl.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fff172a9e68896d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssh_hostkeyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L735)

  Поручает приложению проверить ключ сервера SSH перед продолжением соединения.

  **Форма вызова [`curl_easy_setopt_ssh_hostkeyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L735):**

  ```lm2
  net\curl\curl_easy_setopt_ssh_hostkeyfunction(input_easy input_checkHostKey)
  ```

  <a id="worked-capi_1655242d77493420"></a>
  **Пример на LMX · `curl_easy_setopt_ssh_hostkeyfunction`**

  При подключении к серверу SFTP передадим приложению проверку ключа сервера. В `checkHostKey` уже есть ожидаемое значение.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_hostkeyfunction(easy checkHostKey)
  int: checkReady := status = 0
  ```

  Обработчик сверяет тип, длину и байты ключа. Код `CURLE_OK` разрешает соединение при совпадении.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1655242d77493420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssh_keyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L743)

  Назначает обработчик для сопоставления полученного ключа SSH с записью известного сервера.

  **Форма вызова [`curl_easy_setopt_ssh_keyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L743):**

  ```lm2
  net\curl\curl_easy_setopt_ssh_keyfunction(input_easy input_compareKeys)
  ```

  <a id="worked-capi_cba389d5d1d9133d"></a>
  **Пример на LMX · `curl_easy_setopt_ssh_keyfunction`**

  При работе с файлом `known_hosts` поручим `compareKeys` сопоставлять ключ сервера с сохранённым ключом.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_keyfunction(easy compareKeys)
  int: comparisonReady := status = 0
  ```

  Если ключ отличается, обработчик может отклонить соединение кодом `CURLKHSTAT_REJECT`.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cba389d5d1d9133d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssl_ctx_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L751)

  Позволяет приложению настроить контекст TLS перед согласованием параметров соединения.

  **Форма вызова [`curl_easy_setopt_ssl_ctx_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L751):**

  ```lm2
  net\curl\curl_easy_setopt_ssl_ctx_function(input_easy input_configureTls)
  ```

  <a id="worked-capi_20bddeea57719574"></a>
  **Пример на LMX · `curl_easy_setopt_ssl_ctx_function`**

  Приложение загружает собственный набор доверенных сертификатов. Поручим `configureTls` добавить их в контекст TLS.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssl_ctx_function(easy configureTls)
  int: setupReady := status = 0
  ```

  Обработчик получает контекст перед началом согласования TLS. Порядок добавления сертификатов зависит от используемой библиотеки TLS.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_20bddeea57719574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L759)

  Задаёт адрес для следующей передачи. libcurl сохраняет копию строки с завершающим нулём.

  **Форма вызова [`curl_easy_setopt_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L759):**

  ```lm2
  net\curl\curl_easy_setopt_url(input_easy input_url)
  ```

  <a id="worked-capi_979a7bf098201461"></a>
  **Пример на LMX · `curl_easy_setopt_url`**

  Пусть `url` указывает на строку C `https://example.org/` с завершающим нулём. Запустим запрос после того, как библиотека примет адрес.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_url(easy url)
  if: status = 0
      status := net\curl\curl_easy_perform(easy)
  ```

  При ошибке настройки запрос не отправляется. После запуска `status` хранит результат передачи. Код ответа HTTP получают отдельно.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_979a7bf098201461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_trailerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L767)

  Позволяет сформировать дополнительные заголовки, отправляемые после тела запроса.

  **Форма вызова [`curl_easy_setopt_trailerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L767):**

  ```lm2
  net\curl\curl_easy_setopt_trailerfunction(input_easy input_appendHeaders)
  ```

  <a id="worked-capi_fc270ae18b6eaf82"></a>
  **Пример на LMX · `curl_easy_setopt_trailerfunction`**

  Контрольная сумма станет известна лишь после чтения всего файла. Поручим `appendHeaders` добавить её к завершающим заголовкам.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_trailerfunction(easy appendHeaders)
  int: trailerReady := status = 0
  ```

  При отправке HTTP частями обработчик формирует список заголовков после тела запроса и возвращает `CURL_TRAILERFUNC_OK` при успехе.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fc270ae18b6eaf82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_writefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L775)

  Назначает обработчик, который принимает очередной блок загруженных данных.

  **Форма вызова [`curl_easy_setopt_writefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L775):**

  ```lm2
  net\curl\curl_easy_setopt_writefunction(input_easy input_receiveBody)
  ```

  <a id="worked-capi_f3bffa7b9a42dd97"></a>
  **Пример на LMX · `curl_easy_setopt_writefunction`**

  Ответ сервера будем накапливать в памяти. Поручим `receiveBody` добавлять очередную порцию к уже принятым байтам.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_writefunction(easy receiveBody)
  int: receiverReady := status = 0
  ```

  Размер порции может меняться. Для блока длиной 512 байт обработчик после успешной записи возвращает 512.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f3bffa7b9a42dd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_xferinfofunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L783)

  Назначает обработчик хода передачи с целыми счётчиками байтов. Для уведомлений отключите CURLOPT_NOPROGRESS.

  **Форма вызова [`curl_easy_setopt_xferinfofunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L783):**

  ```lm2
  net\curl\curl_easy_setopt_xferinfofunction(input_easy input_onProgress)
  ```

  <a id="worked-capi_7dc95a54224e822a"></a>
  **Пример на LMX · `curl_easy_setopt_xferinfofunction`**

  Покажем ход загрузки в байтах с помощью `onProgress`. Для уведомлений заранее отключим `CURLOPT_NOPROGRESS`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_xferinfofunction(easy onProgress)
  int: progressReady := status = 0
  ```

  Если получено 512 байт из 2048, индикатор покажет 25 %. При неизвестном полном размере деление нужно пропустить.

  **Реализация C** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7dc95a54224e822a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_socketdata`](../../docs/core_catalog/bindings/typed/curl.lm2#L791)

  Передаёт обработчику событий сокетов контекст приложения, общий для группы передач.

  **Форма вызова [`curl_multi_setopt_socketdata`](../../docs/core_catalog/bindings/typed/curl.lm2#L791):**

  ```lm2
  net\curl\curl_multi_setopt_socketdata(input_multi input_context)
  ```

  <a id="worked-capi_6d10a95f27f1aaf7"></a>
  **Пример на LMX · `curl_multi_setopt_socketdata`**

  У группы передач один цикл событий. Передадим указатель `context` на его данные обработчику сокетов.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketdata(multi context)
  int: contextSet := status = 0
  ```

  Когда поступит событие, обработчик получит тот же указатель. Данные должны оставаться доступными при каждом вызове.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6d10a95f27f1aaf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_pipelining_site_bl`](../../docs/core_catalog/bindings/typed/curl.lm2#L799)

  Передаёт прежний список сайтов с отключённой конвейерной обработкой HTTP. Эта версия libcurl принимает список без изменения поведения.

  **Форма вызова [`curl_multi_setopt_pipelining_site_bl`](../../docs/core_catalog/bindings/typed/curl.lm2#L799):**

  ```lm2
  net\curl\curl_multi_setopt_pipelining_site_bl(input_multi input_sites)
  ```

  <a id="worked-capi_64fb6b4273df88e3"></a>
  **Пример на LMX · `curl_multi_setopt_pipelining_site_bl`**

  Старое приложение передаёт в `sites` список узлов, для которых оно отключало конвейерную обработку HTTP. Последний указатель в списке нулевой.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pipelining_site_bl(multi sites)
  int: accepted := status = 0
  ```

  Параметр сохранён для совместимости. Библиотека принимает список и оставляет порядок обработки запросов прежним.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_64fb6b4273df88e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_content_length_penalty_size`](../../docs/core_catalog/bindings/typed/curl.lm2#L807)

  Передаёт прежний порог размера ответа для конвейерной обработки HTTP. В этой версии параметр не влияет на планирование.

  **Форма вызова [`curl_multi_setopt_content_length_penalty_size`](../../docs/core_catalog/bindings/typed/curl.lm2#L807):**

  ```lm2
  net\curl\curl_multi_setopt_content_length_penalty_size(input_multi input_bytes)
  ```

  <a id="worked-capi_190857a67dbf4492"></a>
  **Пример на LMX · `curl_multi_setopt_content_length_penalty_size`**

  Старое приложение задавало порог 1 МиБ для последовательной отправки запросов по одному соединению HTTP. Проверим, принимает ли библиотека это значение.

  ```lm2
  net\curl\curl_off_t: bytes := 1048576
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_content_length_penalty_size(multi bytes)
  ```

  Значение `status` равно 0. Параметр сохранён для совместимости и на порядок передачи запросов уже не влияет.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_190857a67dbf4492).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_max_total_connections`](../../docs/core_catalog/bindings/typed/curl.lm2#L815)

  Ограничивает общее число одновременно открытых соединений для группы передач. Ноль снимает ограничение.

  **Форма вызова [`curl_multi_setopt_max_total_connections`](../../docs/core_catalog/bindings/typed/curl.lm2#L815):**

  ```lm2
  net\curl\curl_multi_setopt_max_total_connections(input_multi input_limit)
  ```

  <a id="worked-capi_0df37b342782d84a"></a>
  **Пример на LMX · `curl_multi_setopt_max_total_connections`**

  Ограничим группу передач multi шестью одновременно открытыми соединениями.

  ```lm2
  long: limit := 6
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_max_total_connections(multi limit)
  int: configured := status = 0
  ```

  Если настройка принята, новые соединения сверх лимита дождутся свободного места. Несколько запросов могут делить одно соединение.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0df37b342782d84a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_notifyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L823)

  Назначает обработчик уведомлений о событиях группы передач. Нужные события выбираются отдельно.

  **Форма вызова [`curl_multi_setopt_notifyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L823):**

  ```lm2
  net\curl\curl_multi_setopt_notifyfunction(input_multi input_onNotify)
  ```

  <a id="worked-capi_ff9b392e35f0d885"></a>
  **Пример на LMX · `curl_multi_setopt_notifyfunction`**

  Поручим `onNotify` будить цикл событий, когда в очереди появляются сообщения о завершении передач.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_notifyfunction(multi onNotify)
  int: notifierReady := status = 0
  ```

  После регистрации выберите уведомление `CURLMNOTIFY_INFO_READ` через `curl_multi_notify_enable`. Установка обработчика и выбор события выполняются отдельно.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ff9b392e35f0d885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_pushfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L831)

  Позволяет приложению принять или отклонить передачу, предложенную сервером HTTP/2.

  **Форма вызова [`curl_multi_setopt_pushfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L831):**

  ```lm2
  net\curl\curl_multi_setopt_pushfunction(input_multi input_onPush)
  ```

  <a id="worked-capi_c0d61211967ca896"></a>
  **Пример на LMX · `curl_multi_setopt_pushfunction`**

  Сервер HTTP/2 предлагает дополнительные файлы. Подключим `onPush`, чтобы принимать только нужные ресурсы.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pushfunction(multi onPush)
  int: pushReady := status = 0
  ```

  Например, если файл уже есть в кеше, обработчик может отказаться от него кодом `CURL_PUSH_DENY`.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c0d61211967ca896).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_socketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L839)

  Сообщает циклу событий, когда нужно начать или прекратить наблюдение за сокетом.

  **Форма вызова [`curl_multi_setopt_socketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L839):**

  ```lm2
  net\curl\curl_multi_setopt_socketfunction(input_multi input_onSocket)
  ```

  <a id="worked-capi_ee648cfb5e74f23a"></a>
  **Пример на LMX · `curl_multi_setopt_socketfunction`**

  Встроим группу передач в цикл событий. Поручим `onSocket` обновлять список наблюдаемых сокетов.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketfunction(multi onSocket)
  int: watcherReady := status = 0
  ```

  При `CURL_POLL_REMOVE` обработчик снимает сокет с наблюдения. Закрытием сокета управляет libcurl.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ee648cfb5e74f23a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_timerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L847)

  Сообщает циклу событий, на какой срок поставить таймер для очередного вызова libcurl.

  **Форма вызова [`curl_multi_setopt_timerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L847):**

  ```lm2
  net\curl\curl_multi_setopt_timerfunction(input_multi input_onTimer)
  ```

  <a id="worked-capi_43d9c9c1dd3b5942"></a>
  **Пример на LMX · `curl_multi_setopt_timerfunction`**

  Свяжем группу передач multi с обработчиком onTimer, который обновляет таймер цикла событий.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_timerfunction(multi onTimer)
  int: installed := status = 0
  ```

  Нулевой результат подтверждает регистрацию. Когда libcurl передаст интервал −1, обработчику нужно отменить прежний таймер.

  **Реализация C** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_43d9c9c1dd3b5942).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse читает uri/hostinfo и записывает части URI в uptr, используя pool p; unparse читает uptr, flags выбирает включаемые части. Scheme_str задаёт схему для запроса стандартного порта. У getdate p — строка даты. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format и аргументы задают форматируемый текст. Fd — поток вывода; buffer — выходная память. Maxlength ограничивает запись в байтах, включая завершающий NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 — сравниваемые строки; n ограничивает длину сравнения. Variable — имя переменной окружения. Unused у getdate зарезервирован и передаётся как NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | У fread/fwrite arg1 — буфер (выход/вход), arg2 — размер элемента в байтах, arg3 — число элементов, arg4 — поток. У strcasecmp/strncasecmp arg1/arg2 — строки, arg3 — предел сравнения. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1098)

  Разберите заданный URI, заполните все предоставленные field structure apr_uri_t. Это устраняет необходимость многократного извлечения информации о хосте, порте, пути и запросе в модулях.

  **Результат:** APR_SUCCESS для кода успеха или ошибки.

  **Форма вызова [`apr_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1098):**

  ```lm2
  net\apr_util\uri_parse(input_p input_uri input_uptr)
  ```

  **Реализация C:** [apr_uri.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-722)

  Источник: [apr_uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1086) · [apr_uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3e5d83a8f4dbb99d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

  <a id="scenario-more_systems_apu_uri_components"></a>
  **Собрать публичный URL из разобранных частей**

  Разберём URL с именем пользователя, портом и строкой запроса. apr_uri_unparse позволяет выбрать, какие части включать в новую строку.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/platform_extra_apr_util.lm2"

  MoreSystemsApuUriComponents:
      return: int
      run:
          Standard\assert(os\apr\initialize() = AprUtilNative\APR_SUCCESS())
          @os\memory\apr\apr_pool_t: pool := 0
          Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprUtilNative\APR_SUCCESS())
          net\apr_util\apr_uri_t: parts
          Standard\assert(net\apr_util\uri_parse(pool "https://user@example.test:8443/a?x=1" @parts) = AprUtilNative\APR_SUCCESS())
          Standard\assert(Standard\strcmp(parts\hostname "example.test") = 0 && parts\port = 8443)
          Standard\assert(Standard\strcmp(parts\path "/a") = 0 && Standard\strcmp(parts\query "x=1") = 0)
          @char: publicUrl := net\apr_util\uri_unparse(pool @parts AprUtilNative\APR_URI_UNP_OMITUSERINFO() | AprUtilNative\APR_URI_UNP_OMITQUERY())
          Standard\assert(publicUrl != 0 && Standard\strcmp(publicUrl "https://example.test:8443/a") = 0)
          os\memory\apr\pool_destroy(pool)
          os\apr\terminate()
          Standard\puts("public URL = https://example.test:8443/a")
          return: 0
  ```

  Новая строка https://example.test:8443/a сохраняет узел, порт и путь, а данные пользователя и запрос опускаются. Все строки живут до уничтожения пула.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.lm3&lang=ru&ref=main#line-1)

- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1082)

  Особый случай для анализа CONNECT: он поставляется только с частью информации о хосте.

  **Результат:** APR_SUCCESS для кода успеха или ошибки.

  **Форма вызова [`apr_uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1082):**

  ```lm2
  net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
  ```

  **Реализация C:** [apr_uri.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-916)

  Источник: [apr_uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1071) · [apr_uri.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-169) · [Адаптер LMX: net.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_91c7f4fd77a10eaf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1066)

  Возвращает порт по умолчанию для данной схемы. Распознаваемые схемы: http, ftp, https, gopher, wais, nntp, snews и prospero.

  **Результат:** Порт по умолчанию для этой схемы

  **Форма вызова [`apr_uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1066):**

  ```lm2
  net\apr_util\uri_port_of_scheme(input_scheme_str)
  ```

  <a id="worked-capi_83d297b6a90ebddd"></a>
  **Пример на LMX · `apr_uri_port_of_scheme`**

  Соберём входные данные для `uri_port_of_scheme` в одном описании метода.

  ```lm2
  ReadUriPortOfScheme:
      const: @char: scheme_str
      return: net\apr_util\apr_port_t
      run:
          return: net\apr_util\uri_port_of_scheme(scheme_str)
  ```

  При вызове `run` получим значение типа `apr_port_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_uri.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-73)

  Источник: [apr_uri.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1058) · [apr_uri.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_83d297b6a90ebddd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1118)

  Разобрать structure apr_uri_t на string URI. При необходимости отключите пароль из соображений безопасности.

  **Результат:** URI как string

  **Форма вызова [`apr_uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1118):**

  ```lm2
  net\apr_util\uri_unparse(input_p input_uptr input_flags)
  ```

  **Реализация C:** [apr_uri.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-90)

  Источник: [apr_uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1103) · [apr_uri.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-146) · [Адаптер LMX: net.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_264d6a2fe0d67480).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2541)

  NAME curl_getdate()

  **Форма вызова [`curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2541):**

  ```lm2
  net\curl\curl_getdate(input_p input_unused)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Возвращает время в секундах с момента 1 января 1970 string времени, указанной в первом argument. argument времени во втором parameter не используется и должен быть установлен на NULL.

  </details>

  **Реализация C:** [parsedate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=ru#line-718)

  Источник: [curl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2890) · [Адаптер LMX: net.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2532) · [curl.h:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2899) · [Адаптер LMX: net.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_025e62202beef778).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2266)

  NAME curl_getenv()

  **Форма вызова [`curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2266):**

  ```lm2
  net\curl\curl_getenv(input_variable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Возвращает string с malloc(), которая должна быть обработана с помощью curl_free() после завершения использования. устарел - см. lib/README.curlx

  </details>

  **Реализация C:** [getenv.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=ru#line-26)

  Источник: [curl.h:2700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2700) · [Адаптер LMX: net.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2260) · [curl.h:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2708) · [Адаптер LMX: net.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c02ce1a818ab347d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_maprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188)

  **Форма вызова `curl_maprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1417)

  Источник: [mprintf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-74) · [Описание LMX: base_curl.lmx:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c617cd188add3188).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e)

  **Форма вызова `curl_mfprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1488)

  Источник: [mprintf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-58) · [Описание LMX: base_curl.lmx:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_edabcf503cdc9b8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395)

  **Форма вызова `curl_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1498)

  Источник: [mprintf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-56) · [Описание LMX: base_curl.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_861cfc914dec0395).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3)

  **Форма вызова `curl_msnprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1272)

  Источник: [mprintf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-62) · [Описание LMX: base_curl.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6e51b34b7b5738b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_msprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3)

  **Форма вызова `curl_msprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1444)

  Источник: [mprintf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-60) · [Описание LMX: base_curl.lmx:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_33c81082a283eab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2564)

  **Форма вызова [`curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2564):**

  ```lm2
  net\curl\curl_mvaprintf(input_format input_args)
  ```

  **Реализация C:** [mprintf.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1395)

  Источник: [mprintf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b6cb9c4558a62f17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L3065)

  **Форма вызова [`curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L3065):**

  ```lm2
  net\curl\curl_mvfprintf(input_fd input_format input_args)
  ```

  **Реализация C:** [mprintf.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1476)

  Источник: [mprintf.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2c55277186ea4d38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2553)

  **Форма вызова [`curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2553):**

  ```lm2
  net\curl\curl_mvprintf(input_format input_args)
  ```

  **Реализация C:** [mprintf.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1515)

  Источник: [mprintf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:2546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b47b652328fdee2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L3110)

  **Форма вызова [`curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L3110):**

  ```lm2
  net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
  ```

  **Реализация C:** [mprintf.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1247)

  Источник: [mprintf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3099)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d2cc9e88a0d69e8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L3094)

  **Форма вызова [`curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L3094):**

  ```lm2
  net\curl\curl_mvsprintf(input_buffer input_format input_args)
  ```

  **Реализация C:** [mprintf.c:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1508)

  Источник: [mprintf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:3085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3085)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_57feed99c313c3b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2256)

  curl_strequal() и curl_strnequal() подлежат удалению в будущем выпуске.

  **Форма вызова [`curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2256):**

  ```lm2
  net\curl\curl_strequal(input_s1 input_s2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  --- общественная function ---

  </details>

  **Реализация C:** [strequal.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-76)

  Источник: [strequal.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-75) · [curl.h:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2451) · [Адаптер LMX: net.lm2:2249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_24a6fc47304e058f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2507)

  --- общественная function ---

  **Форма вызова [`curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2507):**

  ```lm2
  net\curl\curl_strnequal(input_s1 input_s2 input_n)
  ```

  **Реализация C:** [strequal.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-87)

  Источник: [strequal.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-86) · [curl.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2454) · [Адаптер LMX: net.lm2:2498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fbbdc53a0aa06eeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L3080)

  **Форма вызова [`fread`](../../docs/core_catalog/bindings/net.lm2#L3080):**

  ```lm2
  net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Источник: [stdcheaders.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:3070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0163eb10f6af60f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L2579)

  **Фрагмент исходного примера:**

  ```c
      /* open file for writing */
      out->stream = fopen(out->filename, "wb");
      if(!out->stream)
        return 0; /* failure, cannot open file to write */
    }
    return fwrite(buffer, size, nmemb, out->stream);
  }

  int main(void)
  {
    CURL *curl;
    struct FtpFile ftpfile = {
      "yourfile.bin", /* name to store the file as if successful */
  ```

  Понадобятся сервер SSH/SFTP, учётная запись и ключ, поддерживаемый libssh2, в агенте SSH. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`fwrite`](../../docs/core_catalog/bindings/net.lm2#L2579):**

  ```lm2
  net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Источник: [stdcheaders.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-30) · [Адаптер LMX: net.lm2:2569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2569) · [sftpget.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fsftpget.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_91398fd9669fc0ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2226)

  **Форма вызова [`strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2226):**

  ```lm2
  net\curl\strcasecmp(input_arg1 input_arg2)
  ```

  Источник: [stdcheaders.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-32) · [Адаптер LMX: net.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1899621977d001ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2494)

  **Форма вызова [`strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2494):**

  ```lm2
  net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [stdcheaders.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-33) · [Адаптер LMX: net.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b62ca0d2b02e9f8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

<a id="example-capi_24a6fc47304e058f"></a>
#### Пример на LMX · `curl_strequal`

В адресе записано `HTTP`, а в списке протоколов — `http`. Передадим обе строки C с завершающим нулём.

```lm2
SameProtocol:
    const: @char: supplied
    const: @char: expected
    return: int
    run:
        return: net\curl\curl_strequal(supplied expected)
```

Результат 1 означает, что названия совпали при сравнении без учёта регистра ASCII.

[`curl_strequal`](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_24a6fc47304e058f) · [Исходные данные](../../docs/core_catalog/bindings/base_curl.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/base_curl.help.lm2#L77)

**Практические примеры**

- [Изменить путь URL с правильным экранированием](../../docs/core_catalog/bindings/help/base_curl.ru.md#scenario-more_systems_curl_url_parts)

### Одна передача: easy

Создайте easy-объект, задайте параметры, выполните передачу и запросите её результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl — easy handle. Option определяет тип входного аргумента setopt; info — тип выходного указателя getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name выбирает описание option; next продолжает обход после prev. Action — маска pause/resume. Error — код для текстового описания. |
| `buffer`, `buflen`, `n` | Send читает buffer, recv заполняет его; buflen — число доступных байтов. N получает фактическое число переданных байтов. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn получает сохранённые TLS sessions вместе с userptr. Import принимает ранее экспортированные session_key, shmac и sdata; две длины измеряются в байтах. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3408)

  curl_easy_cleanup() — это внешний интерфейс для очистки/освобождения данного простого handle.

  **Фрагмент исходного примера:**

  ```c
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3408):**

  ```lm2
  net\curl\curl_easy_cleanup(input_curl)
  ```

  **Реализация C:** [easy.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-883)

  Источник: [easy.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-879) · [easy.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-44) · [Адаптер LMX: net.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_225046a52fbf3ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3373)

  NAME curl_easy_duphandle()

  **Форма вызова [`curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3373):**

  ```lm2
  net\curl\curl_easy_duphandle(input_curl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Создает новый handle сеанса Curl с теми же параметрами, которые установлены для переданного handle. Дублирование handle может быть связано только с клонированием данных и параметров, информация о внутреннем состоянии и такие вещи, как постоянные соединения, не могут быть переданы. Это полезно в многопоточных приложениях, когда вы можете запускать curl_easy_duphandle() для каждого нового thread, чтобы избежать серии идентичных вызовов curl_easy_setopt() в каждом thread.

  curl_easy_duphandle() — это внешний интерфейс, позволяющий дублировать
  данный входной простой handle. Возвращенный handle будет новым рабочим handle со всеми параметрами, установленными точно так же, как и handle источника входных данных.

  </details>

  **Реализация C:** [easy.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1002)

  Источник: [easy.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-997) · [easy.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:3367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_beaf9af516f52561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b)

  NAME curl_easy_getinfo()

  **Форма вызова `curl_easy_getinfo`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
  {
    struct myprogress *myp = (struct myprogress *)p;
    CURL *curl = myp->curl;
    curl_off_t curtime = 0;

    curl_easy_getinfo(curl, CURLINFO_TOTAL_TIME_T, &curtime);

    /* under certain circumstances it may be desirable for certain functionality
       to only run every N seconds, in order to do this the transaction time can
       be used */
    if((curtime - myp->lastruntime) >= MINIMAL_PROGRESS_FUNCTIONALITY_INTERVAL) {
      myp->lastruntime = curtime;
      fprintf(stderr, "TOTAL TIME: %" CURL_FORMAT_CURL_OFF_T
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Запросите внутреннюю информацию из сеанса Curl с помощью этой function.
  Третий argument должен указывать на конкретный type используемой опции, который документирован на каждой странице руководства этой опции. Указанные данные заполняются соответствующим образом, и на них можно полагаться только в том случае, если function возвращает CURLE_OK. Эта function предназначена для использования *после* выполненной передачи; все результаты этой function не определены до завершения передачи.

  </details>

  **Реализация C:** [easy.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  Источник: [easy.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-46) · [Описание LMX: base_curl.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-193) · [easy.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-59) · [Описание LMX: base_curl.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_64e04b4d26bae66b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3308)

  curl_easy_init() — это внешний интерфейс для выделения, настройки и инициализации возвращаемого простого handle. Если что-то пойдет не так, возвращается NULL.

  **Фрагмент исходного примера:**

  ```c
  result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3308):**

  ```lm2
  net\curl\curl_easy_init()
  ```

  **Реализация C:** [easy.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-368)

  Источник: [easy.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-364) · [easy.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-41) · [Адаптер LMX: net.lm2:3301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bb3a1e7def17c747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2180)

  **Форма вызова [`curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2180):**

  ```lm2
  net\curl\curl_easy_option_by_id(input_id)
  ```

  **Реализация C — варианты исходников:** [easygetopt.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-59) · [easygetopt.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-85)

  Источник: [options.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d83f346608fa9c1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2245)

  **Форма вызова [`curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2245):**

  ```lm2
  net\curl\curl_easy_option_by_name(input_name)
  ```

  **Реализация C — варианты исходников:** [easygetopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-53) · [easygetopt.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-79)

  Источник: [options.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-59) · [Адаптер LMX: net.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_aaf3d553857445ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3500)

  Перебирает доступные параметры

  **Форма вызова [`curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3500):**

  ```lm2
  net\curl\curl_easy_option_next(input_prev)
  ```

  **Реализация C — варианты исходников:** [easygetopt.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-65) · [easygetopt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-91)

  Источник: [easygetopt.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-64) · [options.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:3494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3631c6d89d8fbb87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2965)

  NAME curl_easy_pause()

  **Форма вызова [`curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2965):**

  ```lm2
  net\curl\curl_easy_pause(input_curl input_action)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  function curl_easy_pause приостанавливает или возобновляет передачу. Выберите новое состояние, установив bitmask действия, используйте удобные определения ниже.

  curl_easy_pause() позволяет приложению приостанавливать или возобновлять определенную передачу и направление. Эта function устанавливает полностью новое состояние для текущего соединения, с которым работает этот простой handle.

  Примечание: если у вас приостановлен прием и вы вызываете эту function, чтобы отменить паузу, на этом этапе вы можете вызвать callback записи.

  Действие — это bitmask, состоящая из bit CURLPAUSE_* в файле curl/curl.h.

  Примечание. Это одна из немногих function API, которую можно вызывать из callback.

  </details>

  **Реализация C:** [easy.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1194)

  Источник: [easy.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1181) · [curl.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3273) · [Адаптер LMX: net.lm2:2957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2957)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ab559074f9c3151d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2982)

  NAME curl_easy_recv()

  **Форма вызова [`curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2982):**

  ```lm2
  net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Получает данные из подключенного socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

  </details>

  **Реализация C:** [easy.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1300)

  Источник: [easy.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2970) · [easy.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92223f22e4fb4985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3414)

  NAME curl_easy_reset()

  **Форма вызова [`curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3414):**

  ```lm2
  net\curl\curl_easy_reset(input_curl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Повторно инициализирует handle скручивания значениями по умолчанию. Это вернет handle в то же состояние, в котором он был при создании.

  Он сохраняет: живые соединения, cache сеанса ID, cache DNS и файлы cookie.

  curl_easy_reset() — это внешний интерфейс, который позволяет приложению повторно инициализировать handle сеанса, используя значения по умолчанию.

  </details>

  **Реализация C:** [easy.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1142)

  Источник: [easy.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1138) · [easy.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3a658951007c2916).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2931)

  NAME curl_easy_send()

  **Форма вызова [`curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2931):**

  ```lm2
  net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Отправляет данные через подключенный socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

  Отправляет данные через подключенный socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

  </details>

  **Реализация C:** [easy.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1371)

  Источник: [easy.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1367) · [easy.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b9ff88788ecc8aaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc)

  **Форма вызова `curl_easy_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

    /* Perform the request, result gets the return code */
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Реализация C:** [setopt.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  Источник: [easy.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-42) · [Описание LMX: base_curl.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-206) · [http-post.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0aa67a0801ca23dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L3018)

  NAME curl_easy_ssls_export()

  **Форма вызова [`curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L3018):**

  ```lm2
  net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  function curl_easy_ssls_export перебирает все сеансы SSL, хранящиеся в простом handle (или базовом общем ресурсе), и вызывает переданный callback.

  </details>

  **Реализация C:** [easy.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1437)

  Источник: [curl.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3322) · [Адаптер LMX: net.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3007) · [curl.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3332) · [Адаптер LMX: net.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fbe67489847645ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2859)

  NAME curl_easy_ssls_import()

  **Форма вызова [`curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2859):**

  ```lm2
  net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  function curl_easy_ssls_import добавляет ранее экспортированный сеанс SSL в cache сеансов SSL простого handle (или базового общего ресурса).

  </details>

  **Реализация C:** [easy.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1409)

  Источник: [curl.h:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3293) · [Адаптер LMX: net.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2843) · [curl.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3301) · [Адаптер LMX: net.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2843)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b214fdcd95bfb5d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2158)

  NAME curl_easy_strerror()

  **Фрагмент исходного примера:**

  ```c
      /* Perform the request, result gets the return code */
      result = curl_easy_perform(curl);
      /* Check for errors */
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2158):**

  ```lm2
  net\curl\curl_easy_strerror(input_error)
  ```

  <a id="worked-capi_2f7fae68b63fb233"></a>
  **Пример на LMX · `curl_easy_strerror`**

  Сохраним адрес, возвращённый `curl_easy_strerror`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\curl\curl_easy_strerror(givenError)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  function curl_easy_strerror можно использовать для преобразования значения CURLcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

  </details>

  **Реализация C:** [strerror.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-34)

  Источник: [curl.h:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3251) · [Адаптер LMX: net.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2152) · [curl.h:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3260) · [Адаптер LMX: net.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2f7fae68b63fb233).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3389)

  NAME curl_easy_upkeep()

  **Форма вызова [`curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3389):**

  ```lm2
  net\curl\curl_easy_upkeep(input_curl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Выполняет поддержку соединения для данного handle сеанса.

  Выполняет поддержку соединения для данного handle сеанса.

  </details>

  **Реализация C:** [easy.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1396)

  Источник: [easy.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1393) · [easy.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e4c4e2223f807aab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Репозиторий: curl](https://github.com/curl/curl)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape читает string заданной байтовой длины; нулевая входная длина означает строку до NUL. Outlength получает длину декодированных байтов. Возвращённая строка освобождается curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header выбирает name и его вхождение nameindex, источник origin и номер request, возвращая запись через hout. Nextheader продолжает после prev. Pushheader ищет в h по name либо индексу num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append добавляет строку data к list. U/in — URL object; what выбирает часть URL. Set читает part, get возвращает выделенную строку через part; flags задаёт режим. Error выбирает текст ошибки. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q — pbuf. Add_header резервирует header_size_increment байтов перед payload; remove/free_header убирает указанное число байтов. У pbuf_header положительный header_size добавляет место, отрицательный убирает. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2874)

  NAME curl_easy_escape()

  **Форма вызова [`curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2874):**

  ```lm2
  net\curl\curl_easy_escape(input_curl input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Экранирует string URL (преобразует все буквы, считающиеся незаконными в URL-адресах, в их версии %XX). Эта function возвращает новую выделенную string или NULL, если произошла ошибка.

  Экранирует для URL заданную неэкранированную string заданной длины.
  'data' игнорируется, поскольку 7.82.0.

  </details>

  **Реализация C:** [escape.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-156)

  Источник: [escape.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-153) · [curl.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2719) · [Адаптер LMX: net.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d906f296f48c763b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2914)

  общедоступный API

  **Фрагмент исходного примера:**

  ```c
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  if(CURLHE_OK == curl_easy_header(curl, "Content-Type", 0, CURLH_HEADER,
                                   -1, &header))
    printf("Got content-type: %s\n", header->value);

  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2914):**

  ```lm2
  net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
  ```

  **Реализация C — варианты исходников:** [headers.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-56) · [headers.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-485)

  Источник: [headers.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-55) · [header.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=ru#line-58) · [Адаптер LMX: net.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d0c2ec1b38c6544e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L3051)

  общедоступный API

  **Фрагмент исходного примера:**

  ```c
  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
    do {
      h = curl_easy_nextheader(curl, CURLH_HEADER, -1, prev);
      if(h)
        printf(" %s: %s (%u)\n", h->name, h->value, (unsigned int)h->amount);
      prev = h;
    } while(h);
  }
  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L3051):**

  ```lm2
  net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
  ```

  **Реализация C — варианты исходников:** [headers.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-218) · [headers.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-501)

  Источник: [headers.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-217) · [header.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3038)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2a234657cd441322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2891)

  NAME curl_easy_unescape()

  **Форма вызова [`curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2891):**

  ```lm2
  net\curl\curl_easy_unescape(input_curl input_string input_inlength input_outlength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Отменяет экранирование кодировки URL в string (преобразует все коды %XX в их битовые версии 8). Эта function возвращает новую выделенную string или NULL, если произошла ошибка.
  Примечание о преобразовании. На платформах, отличных от ASCII, коды ASCII %XX преобразуются в кодировку хоста.

  Отменяет экранирование заданной экранированной string URL заданной длины. Возвращает pointer на выделенную string длиной, указанной в *olen.
  Если длина == 0, предполагается, что длина равна strlen(string).
  Если olen == NULL, длина вывода не сохраняется.
  'data' игнорируется, поскольку 7.82.0.

  </details>

  **Реализация C:** [escape.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-312)

  Источник: [escape.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-305) · [curl.h:2736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2736) · [Адаптер LMX: net.lm2:2879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_31b6df92ceabde26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2520)

  предыдущая версия:

  **Форма вызова [`curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2520):**

  ```lm2
  net\curl\curl_escape(input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  для ABI-совместимость с предыдущими версиями

  </details>

  **Реализация C:** [escape.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-36)

  Источник: [escape.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-35) · [curl.h:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2732) · [Адаптер LMX: net.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_da64c0f3926c796e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3272)

  function доступа к заголовку push. Используется только из callback push

  **Форма вызова [`curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3272):**

  ```lm2
  net\curl\curl_pushheader_byname(input_h input_name)
  ```

  **Реализация C — варианты исходников:** [http2.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-696) · [http2.c:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3009)

  Источник: [http2.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-693) · [multi.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:3264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3f88402d7ade763e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3284)

  **Форма вызова [`curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3284):**

  ```lm2
  net\curl\curl_pushheader_bynum(input_h input_num)
  ```

  <a id="worked-capi_51bbd504ea7aa380"></a>
  **Пример на LMX · `curl_pushheader_bynum`**

  Сохраним адрес, возвращённый `curl_pushheader_bynum`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := net\curl\curl_pushheader_bynum(h num)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C — варианты исходников:** [http2.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-680) · [http2.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3002)

  Источник: [multi.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_51bbd504ea7aa380).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3297)

  NAME curl_slist_append()

  **Фрагмент исходного примера:**

  ```c
  curl = curl_easy_init();
  if(curl) {
    struct curl_slist *chunk = NULL;

    /* Remove a header curl would otherwise add by itself */
    chunk = curl_slist_append(chunk, "Accept:");

    /* Add a custom header */
    chunk = curl_slist_append(chunk, "Another: yes");

    /* Modify a header curl otherwise adds differently */
    chunk = curl_slist_append(chunk, "Host: example.com");

  ```

  Подготовьте локальный сервер HTTP или замените адрес localhost в исходнике. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3297):**

  ```lm2
  net\curl\curl_slist_append(input_list input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Добавляет string в связанный список. Если списка не существует, он создается первым.
  Возвращает новый список после добавления.

  curl_slist_append() добавляет string в связанный список. Она всегда возвращает адрес первой record, поэтому вы можете использовать эту function как function инициализации, а также function добавления. Если вас это раздражает, создайте отдельную function _init и вызывайте ее соответствующим образом из программы.

  </details>

  **Реализация C:** [slist.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-85)

  Источник: [slist.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-78) · [curl.h:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2870) · [Адаптер LMX: net.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_77ed6ee7f7815598).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3530)

  NAME curl_slist_free_all()

  **Фрагмент исходного примера:**

  ```c

      /* always cleanup */
      curl_easy_cleanup(curl);

      /* free the custom headers */
      curl_slist_free_all(chunk);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Подготовьте локальный сервер HTTP или замените адрес localhost в исходнике. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3530):**

  ```lm2
  net\curl\curl_slist_free_all(input_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  освободите ранее созданный curl_slist.

  будь милым и очисти ресурсы

  </details>

  **Реализация C:** [slist.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-124)

  Источник: [slist.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-123) · [curl.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2881) · [Адаптер LMX: net.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92dbb5fb8e17cde2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2527)

  предыдущая версия

  **Форма вызова [`curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2527):**

  ```lm2
  net\curl\curl_unescape(input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  для ABI-совместимость с предыдущими версиями

  </details>

  **Реализация C:** [escape.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-42)

  Источник: [escape.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-41) · [curl.h:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2752) · [Адаптер LMX: net.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9c8f34182d0750e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L3335)

  curl_url() создает новый handle CURLU и возвращает pointer на него. Должен быть освобожден с помощью curl_url_cleanup().

  **Фрагмент исходного примера:**

  ```c
  CURLcode result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_url`](../../docs/core_catalog/bindings/net.lm2#L3335):**

  ```lm2
  net\curl\curl_url()
  ```

  **Реализация C:** [urlapi.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1412)

  Источник: [urlapi.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3329) · [urlapi.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3329)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c6d8a63c6aafabe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url](https://curl.se/libcurl/c/curl_url.html) · [Репозиторий: curl](https://github.com/curl/curl)

  <a id="scenario-more_systems_curl_url_parts"></a>
  **Изменить путь URL с правильным экранированием**

  Разберём URL с переходом a/../b, затем заменим путь на «/red blue». curl хранит части URL отдельно и кодирует пробел при записи пути.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_curl.lm2"

  MoreSystemsCurlUrlParts:
      return: int
      run:
          @net\curl\CURLU: url := net\curl\curl_url()
          Standard\assert(url != 0)
          Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_URL() "https://example.test/a/../b" 0) = CurlNative\CURLUE_OK())
          @char: text := 0
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text 0) = CurlNative\CURLUE_OK() && Standard\strcmp(text "/b") = 0)
          net\curl\curl_free(text)
          Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_PATH() "/red blue" CurlNative\CURLU_URLENCODE()) = CurlNative\CURLUE_OK())
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_URL() @text 0) = CurlNative\CURLUE_OK())
          Standard\assert(Standard\strcmp(text "https://example.test/red%20blue") = 0)
          net\curl\curl_free(text)
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text CurlNative\CURLU_URLDECODE()) = CurlNative\CURLUE_OK())
          Standard\assert(Standard\strcmp(text "/red blue") = 0)
          net\curl\curl_free(text)
          net\curl\curl_url_cleanup(url)
          Standard\puts("URL = https://example.test/red%20blue")
          return: 0
  ```

  Начальный путь нормализуется до /b. Полный URL становится https://example.test/red%20blue, а запрос декодированного пути возвращает «/red blue».

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.lm3&lang=ru&ref=main#line-1)

- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3476)

  curl_url_cleanup() освобождает handle CURLU и связанные с ним ресурсы, используемые для анализа URL. Он не освобождает string, ранее возвращенные с помощью URL API..

  **Фрагмент исходного примера:**

  ```c
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));
    }

  cleanup:
    curl_url_cleanup(urlp);
    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3476):**

  ```lm2
  net\curl\curl_url_cleanup(input_u)
  ```

  **Реализация C:** [urlapi.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1417)

  Источник: [urlapi.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:3470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3470) · [urlapi.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:3470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4c6a748e9b425ef1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3489)

  curl_url_dup() дублирует handle CURLU и возвращает новую копию. Новый handle также необходимо освободить с помощью curl_url_cleanup().

  **Форма вызова [`curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3489):**

  ```lm2
  net\curl\curl_url_dup(input_in)
  ```

  **Реализация C:** [urlapi.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1434)

  Источник: [urlapi.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3481) · [urlapi.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d77164632747734a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L3129)

  curl_url_get() извлекает определенную часть URL из handle CURLU. Возвращает error code. Возвращенный pointer впоследствии необходимо освободить с помощью curl_free().

  **Форма вызова [`curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L3129):**

  ```lm2
  net\curl\curl_url_get(input_u input_what input_part input_flags)
  ```

  **Реализация C:** [urlapi.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1682)

  Источник: [urlapi.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3115) · [urlapi.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9361f87c1683fde4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2838)

  curl_url_set() устанавливает определенную часть URL в handle CURLU. Возвращает error code. Переданная string копируется. Передача NULL вместо string части очищает эту часть.

  **Фрагмент исходного примера:**

  ```c
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2838):**

  ```lm2
  net\curl\curl_url_set(input_u input_what input_part input_flags)
  ```

  **Реализация C:** [urlapi.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-2090)

  Источник: [urlapi.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2825) · [urlapi.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-142) · [Адаптер LMX: net.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f5e5d0ca05df4fe6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L2135)

  curl_url_strerror() превращает значение CURLUcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

  **Фрагмент исходного примера:**

  ```c
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* set urlp to use as working URL */
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L2135):**

  ```lm2
  net\curl\curl_url_strerror(input_error)
  ```

  **Реализация C:** [strerror.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-420)

  Источник: [urlapi.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2128) · [urlapi.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f8fddac1b197a527).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22738)

  Корректирует pointer payload для отображения заголовков в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22738):**

  ```lm2
  net\lwip\pbuf_add_header(input_p input_header_size_increment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка.

  field ->payload, ->tot_len и ->len настроены.

  </details>

  **Реализация C:** [pbuf.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-556)

  Источник: [pbuf.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-535) · [pbuf.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-288) · [Адаптер LMX: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22726)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3673f12eb7816299).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:288 (lwip: pbuf_add_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-288) · [Адаптер LMX: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22726)

- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22746)

  То же, что `pbuf_add_header`, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

  **Форма вызова [`pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22746):**

  ```lm2
  net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
  ```

  **Реализация C:** [pbuf.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-566)

  Источник: [pbuf.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-561) · [pbuf.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-289) · [Адаптер LMX: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22726)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f8a1dfc1fd2cd4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:289 (lwip: pbuf_add_header_force)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-289) · [Адаптер LMX: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22726)

- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22787)

  Аналогично pbuf_header(-size), но удаляет ссылку на заголовок pbufs для (размер >= p->len)

  **Результат:** новая голова, пбуф

  **Форма вызова [`pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22787):**

  ```lm2
  net\lwip\pbuf_free_header(input_q input_size)
  ```

  **Реализация C:** [pbuf.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-676)

  Источник: [pbuf.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-666) · [pbuf.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:22777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22777)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fa7f683291442755).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:291 (lwip: pbuf_free_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:22777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22777)

- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22712)

  Настраивает pointer payload, чтобы скрыть или показать заголовки в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22712):**

  ```lm2
  net\lwip\pbuf_header(input_p input_header_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка (dis).

  field ->payload, ->tot_len и ->len настроены.

  </details>

  **Реализация C:** [pbuf.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-651)

  Источник: [pbuf.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-630) · [pbuf.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22699)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_893076b6f59346b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:286 (lwip: pbuf_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22699)

- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22721)

  То же, что pbuf_header, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

  **Форма вызова [`pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22721):**

  ```lm2
  net\lwip\pbuf_header_force(input_p input_header_size)
  ```

  **Реализация C:** [pbuf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-661)

  Источник: [pbuf.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-656) · [pbuf.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22699)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5c1d7fd536950af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:287 (lwip: pbuf_header_force)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22699)

- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22760)

  Настраивает pointer payload, чтобы скрыть заголовки в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22760):**

  ```lm2
  net\lwip\pbuf_remove_header(input_p input_header_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Корректирует pointer ->payload так, чтобы в payload pbuf исчезло место для заголовка.

  field ->payload, ->tot_len и ->len настроены.

  </details>

  **Реализация C:** [pbuf.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-587)

  Источник: [pbuf.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-571) · [pbuf.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-290) · [Адаптер LMX: net.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22750)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3ad1a9c7b5b5781c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:290 (lwip: pbuf_remove_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-290) · [Адаптер LMX: net.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22750)

### Тело запроса и multipart

Части multipart задают данные, имя поля и связанные заголовки тела запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl выбирает передачу; mime/form хранит multipart-тело, part — его часть. Formadd обновляет начало httppost и конец last_post; subparts вкладывает другое MIME-тело. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data — содержимое части, datasize — его длина в байтах. Filedata читает файл filename; mime_filename задаёт имя файла для получателя. Name/mimetype/encoding задают имя поля, MIME type и кодирование. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb получает callbacks чтения, перемещения и освобождения с общим arg. Formget передаёт сериализованные части callback append с arg. Varargs у formadd задаёт свойства добавляемой части. |
| `headers`, `take_ownership` | Headers — список заголовков части; take_ownership определяет, освобождает ли его MIME object. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3383)

  curl_easy_perform() — это внешний интерфейс, который выполняет блокирующую передачу, как было настроено ранее.

  **Фрагмент исходного примера:**

  ```c
  curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
  /* Now specify the POST data */
  curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  /* Perform the request, result gets the return code */
  result = curl_easy_perform(curl);
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3383):**

  ```lm2
  net\curl\curl_easy_perform(input_curl)
  ```

  **Реализация C:** [easy.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-849)

  Источник: [easy.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-845) · [easy.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-43) · [Адаптер LMX: net.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e6f36bbff10761af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formadd`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82)

  **Форма вызова `curl_formadd`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-615) · [formdata.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-850)

  Источник: [curl.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2662) · [Описание LMX: base_curl.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d7429ac70a754f82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formfree`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508)

  curl_formfree() — это внешняя function, позволяющая освободить всю цепочку сообщений формы.

  **Форма вызова `curl_formfree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-671) · [formdata.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-867)

  Источник: [formdata.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-667) · [curl.h:2698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2698) · [Описание LMX: base_curl.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ca5c02049f0b8508).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formget`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b)

  curl_formget() Сериализуйте структуру curl_httppost. В случае успеха возвращает 0.

  **Форма вызова `curl_formget`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-633) · [formdata.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-858)

  Источник: [formdata.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-626) · [curl.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2688) · [Описание LMX: base_curl.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5d96da4dee86cf7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3511)

  NAME curl_mime_addpart()

  **Форма вызова [`curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3511):**

  ```lm2
  net\curl\curl_mime_addpart(input_mime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Добавьте новую пустую часть в заданный context mime и верните handle созданной части.

  Создайте часть mime и добавьте ее в список частей handle mime.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1278) · [mime.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2245)

  Источник: [mime.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1277) · [curl.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2482) · [Адаптер LMX: net.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9b1e48e1140819a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3206)

  NAME curl_mime_data()

  **Форма вызова [`curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3206):**

  ```lm2
  net\curl\curl_mime_data(input_part input_data input_datasize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите источник данных части mime из данных memory,

  Установите содержимое части mime из данных memory.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1337) · [mime.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2279)

  Источник: [mime.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1336) · [curl.h:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2530) · [Адаптер LMX: net.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6cc3058b3d13ee35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3229)

  NAME curl_mime_data_cb()

  **Форма вызова [`curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3229):**

  ```lm2
  net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите источник данных части mime из callback.

  Установите содержимое части mime из callback.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1479) · [mime.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2294)

  Источник: [mime.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1478) · [curl.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2550) · [Адаптер LMX: net.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_91ae41d0baab0760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L3143)

  NAME curl_mime_encoder()

  **Форма вызова [`curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L3143):**

  ```lm2
  net\curl\curl_mime_encoder(input_part input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите кодер передачи mime-данных.

  Установите кодер передачи mime-данных.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1438) · [mime.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2272)

  Источник: [mime.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1437) · [curl.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2520) · [Адаптер LMX: net.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_930fa55d6f440a7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3156)

  NAME curl_mime_filedata()

  **Форма вызова [`curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3156):**

  ```lm2
  net\curl\curl_mime_filedata(input_part input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите источник данных части mime из именованного файла.

  Установите содержимое mime-части из именованного локального файла.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1364) · [mime.c:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2287)

  Источник: [mime.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1363) · [curl.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2540) · [Адаптер LMX: net.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_09ee675dbb504652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3164)

  NAME curl_mime_filename()

  **Форма вызова [`curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3164):**

  ```lm2
  net\curl\curl_mime_filename(input_part input_filename)
  ```

  <a id="worked-capi_702a710aae35a2f4"></a>
  **Пример на LMX · `curl_mime_filename`**

  Соберём входные данные для `curl_mime_filename` в одном описании метода.

  ```lm2
  ReadCurlMimeFilename:
      @net\curl\curl_mimepart: part
      const: @char: filename
      return: net\curl\CURLcode
      run:
          return: net\curl\curl_mime_filename(part filename)
  ```

  При вызове `run` получим значение типа `CURLcode`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите имя удаленного файла части mime.

  Установите имя удаленного файла части mime.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1320) · [mime.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2258)

  Источник: [mime.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1319) · [curl.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2501) · [Адаптер LMX: net.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_702a710aae35a2f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3520)

  NAME curl_mime_free()

  **Форма вызова [`curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3520):**

  ```lm2
  net\curl\curl_mime_free(input_mime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  освободить handle mime и его подструктуры.

  Нерекурсивно удалите handle mime и его части.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1094) · [mime.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2240)

  Источник: [mime.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1093) · [curl.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2473) · [Адаптер LMX: net.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b481787d032f339a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3259)

  NAME curl_mime_headers()

  **Форма вызова [`curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3259):**

  ```lm2
  net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите заголовки частей mime.

  Установите заголовки частей mime.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1461) · [mime.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2316)

  Источник: [mime.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1460) · [curl.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2573) · [Адаптер LMX: net.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_830f31febd312f8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3424)

  NAME curl_mime_init()

  **Форма вызова [`curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3424):**

  ```lm2
  net\curl\curl_mime_init(input_easy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Создайте context mime и верните его handle. Простой parameter — это целевой handle.

  Mime не скомпилирован: определите заглушки для function, на которые ссылаются извне.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1246) · [mime.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2234)

  Источник: [mime.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2233) · [curl.h:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2463) · [Адаптер LMX: net.lm2:3418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3632f1ce8af6a479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3190)

  NAME curl_mime_name()

  **Форма вызова [`curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3190):**

  ```lm2
  net\curl\curl_mime_name(input_part input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите имя части mime/form.

  Установите имя части mime.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1303) · [mime.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2251)

  Источник: [mime.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1302) · [curl.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2492) · [Адаптер LMX: net.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e64a5792f2125256).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3243)

  NAME curl_mime_subparts()

  **Форма вызова [`curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3243):**

  ```lm2
  net\curl\curl_mime_subparts(input_part input_subparts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите источник данных части mime из подчастей.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1553) · [mime.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2309)

  Источник: [curl.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2564) · [Адаптер LMX: net.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3234) · [curl.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2571) · [Адаптер LMX: net.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_af47510b16345f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3177)

  NAME curl_mime_type()

  **Форма вызова [`curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3177):**

  ```lm2
  net\curl\curl_mime_type(input_part input_mimetype)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Установите type части пантомимы.

  Установите type части пантомимы.

  </details>

  **Реализация C — варианты исходников:** [mime.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1412) · [mime.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2265)

  Источник: [mime.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1411) · [curl.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2511) · [Адаптер LMX: net.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_09eb18e37e6575a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`p` — адрес памяти, которую вернула выделяющая память функция libcurl; curl_free освобождает этот участок.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L3362)

  NAME curl_free()

  **Форма вызова [`curl_free`](../../docs/core_catalog/bindings/net.lm2#L3362):**

  ```lm2
  net\curl\curl_free(input_p)
  ```

  <a id="worked-capi_570104005b07b024"></a>
  **Пример на LMX · `curl_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\curl\curl_free(p)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `curl_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Предусмотрено освобождение от выделения в той же единице трансляции, которая выполнила выделение. Добавлен в libcurl 7.10.

  Для операционных систем/сред, которые используют разные системы malloc/free для приложения и этой библиотеки, мы предоставляем бесплатную версию, использующую систему memory библиотеки.

  </details>

  **Реализация C:** [escape.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-339)

  Источник: [escape.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-336) · [curl.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:3357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_570104005b07b024).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags выбирает глобальные подсистемы. Init_mem получает callbacks malloc/free/realloc/strdup/calloc в m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset выбирает TLS backend по id или name; avail возвращает список доступных backends. |
| `config`, `stamp` | Config задаёт категории трассировки. Stamp указывает версию структуры сведений, запрашиваемой через version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3352)

  NAME curl_global_cleanup()

  **Фрагмент исходного примера:**

  ```c
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3352):**

  ```lm2
  net\curl\curl_global_cleanup()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  curl_global_cleanup() следует вызывать ровно один раз для каждого приложения, использующего libcurl.

  curl_global_cleanup() глобально очищает завиток.

  </details>

  **Реализация C:** [easy.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-289)

  Источник: [easy.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-286) · [curl.h:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2799) · [Адаптер LMX: net.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_393d7668044fb391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2481)

  NAME curl_global_init()

  **Фрагмент исходного примера:**

  ```c
  {
    CURL *curl;
    CURLcode result;

    /* In Windows, this inits the Winsock stuff */
    result = curl_global_init(CURL_GLOBAL_ALL);
    if(result != CURLE_OK)
      return (int)result;

    /* get a curl handle */
    curl = curl_easy_init();
    if(curl) {
      /* First set the URL that is about to receive our POST. This URL can
  ```

  Замените `postit.example.com` адресом своего обработчика POST. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2481):**

  ```lm2
  net\curl\curl_global_init(input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  curl_global_init() следует вызывать ровно один раз для каждого приложения, использующего libcurl, и перед любым вызовом других function libcurl.

  Эта function является thread-safe, если CURL_VERSION_THREADSAFE установлен в flag curl_version_info_data.features (выборка с помощью curl_version_info()).

  curl_global_init()  глобально инициализирует Curl с учетом побитового набора различных function того, что инициализировать.

  </details>

  **Реализация C:** [easy.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-233)

  Источник: [easy.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-229) · [curl.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2766) · [Адаптер LMX: net.lm2:2475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0f3b55fc07f96b64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2615)

  NAME curl_global_init_mem()

  **Форма вызова [`curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2615):**

  ```lm2
  net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  curl_global_init() или curl_global_init_mem() следует вызывать ровно один раз для каждого приложения, использующего libcurl. Эту function можно использовать для инициализации libcurl и установки пользовательских callback управления memory. Пользователи могут реализовать процедуры управления memory для проверки утечек memory, проверки неправильного использования библиотеки Curl и т. д. Зарегистрированные пользователем процедуры callback вызываются этой библиотекой вместо процедур управления системной memory, таких как malloc, free и т. д.

  curl_global_init_mem() глобально инициализирует Curl, а также регистрирует предоставленные пользователем процедуры callback.

  </details>

  **Реализация C:** [easy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-249)

  Источник: [easy.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-245) · [curl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2779) · [Адаптер LMX: net.lm2:2599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_963668ef3b257294).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2594)

  curl_global_sslset() глобально инициализирует используемый бэкэнд SSL.

  **Форма вызова [`curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2594):**

  ```lm2
  net\curl\curl_global_sslset(input_id input_name input_avail)
  ```

  **Реализация C:** [easy.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-350)

  Источник: [easy.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-347) · [curl.h:2867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2867) · [Адаптер LMX: net.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a4f0df4269109bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2236)

  NAME curl_global_trace()

  **Форма вызова [`curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2236):**

  ```lm2
  net\curl\curl_global_trace(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  curl_global_trace() можно вызвать при запуске приложения, чтобы настроить, какие компоненты в curl должны участвовать в трассировке.

  Эта function является thread-safe, если CURL_VERSION_THREADSAFE установлен в flag curl_version_info_data.features (выборка с помощью curl_version_info()).

  curl_global_trace()  глобально инициализирует ведение журнала Curl.

  </details>

  **Реализация C:** [easy.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-330)

  Источник: [easy.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-327) · [curl.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2809) · [Адаптер LMX: net.lm2:2230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9b1e58ae188d4e29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L3344)

  NAME curl_version()

  **Форма вызова [`curl_version`](../../docs/core_catalog/bindings/net.lm2#L3344):**

  ```lm2
  net\curl\curl_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Возвращает статическую string ASCII версии libcurl.

  curl_version() возвращает pointer на статический buffer.

  Он реализован для многопоточной работы, гарантируя, что повторные вызовы генерируют одну и ту же string и никогда не записывают в данные временные данные, такие как нули.

  </details>

  **Реализация C:** [version.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-140)

  Источник: [version.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-130) · [curl.h:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2710) · [Адаптер LMX: net.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_73b66e32017748d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2215)

  NAME curl_version_info()

  **Форма вызова [`curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2215):**

  ```lm2
  net\curl\curl_version_info(input_stamp)
  ```

  <a id="worked-capi_8de366afb6fc7876"></a>
  **Пример на LMX · `curl_version_info`**

  Сохраним адрес, возвращённый `curl_version_info`, и проверим его перед обращением к данным.

  ```lm2
  @net\curl\curl_version_info_data: address := net\curl\curl_version_info(stamp)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Эта function возвращает pointer на статическую копию структуры информации о версии. См. выше.

  </details>

  **Реализация C:** [version.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-574)

  Источник: [curl.h:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3241) · [Адаптер LMX: net.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2209) · [curl.h:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3249) · [Адаптер LMX: net.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_8de366afb6fc7876).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Несколько передач: multi

Multi объединяет передачи и сообщает, когда им требуется сокет, таймер или обработка завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M управляет набором easy handles curl. Option выбирает вход setopt; info выбирает показатель, записываемый в pvalue. Notification выбирает уведомления; error — код ошибки. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign связывает sockp с сокетом sockfd. Socket_action получает сокет s и маску готовности ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset заполняет наборы ожидания и max_fd. Running_handles получает число незавершённых передач; msgs_in_queue — число оставшихся сообщений после info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait учитывает extra_nfds дополнительных дескрипторов extra_fds, ждёт до timeout_ms миллисекунд и возвращает число готовых через ret. Multi_timeout записывает рекомендованное ожидание в timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds заполняет массив ufds ёмкостью size элементов; fd_count сообщает число требуемых дескрипторов. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2677)

  Имя: curl_multi_add_handle()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);

      if(!mresult)
        /* wait for activity, timeout or "nothing" */
        mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2677):**

  ```lm2
  net\curl\curl_multi_add_handle(input_m input_curl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: добавление стандартного handle завитка в мультистек

  </details>

  **Реализация C:** [multi.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-573)

  Источник: [multi.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-128) · [Адаптер LMX: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2668) · [multi.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6221abd410beecac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2663)

  Имя: curl_multi_assign()

  **Результат:** error code CURLM.

  **Форма вызова [`curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2663):**

  ```lm2
  net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Эта function устанавливает связь в мультидескрипторе между данным socket и частным pointer приложения. Это (только) полезно для использования curl_multi_socket.

  </details>

  **Реализация C:** [multi.c:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3835)

  Источник: [multi.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-441) · [Адаптер LMX: net.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2652) · [multi.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-450) · [Адаптер LMX: net.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cb05bf14aa944f2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3436)

  Имя: curl_multi_cleanup()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  curl_global_cleanup();

  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3436):**

  ```lm2
  net\curl\curl_multi_cleanup(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Очищает и удаляет весь мультистек. Он никоим образом не освобождает и не затрагивает отдельные удобные ручки. Нам нужно определить, в каком состоянии будут эти handle, если эта function будет вызвана в середине передачи.

  </details>

  **Реализация C:** [multi.c:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2984)

  Источник: [multi.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-219) · [Адаптер LMX: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3429) · [multi.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2b628589caaae459).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2706)

  Имя: curl_multi_fdset()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2706):**

  ```lm2
  net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Спросите у Curl наборы fd_set. Приложение может использовать их для включения select() или poll(). Мы хотим, чтобы curl_multi_perform() вызывался, как только один из них будет готов.

  </details>

  **Реализация C:** [multi.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1240)

  Источник: [multi.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2690) · [multi.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2690)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6894d80b99b9bf51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3454)

  Имя: curl_multi_get_handles()

  **Результат:** NULL при ошибке; иначе — pointer типа CURL ** на array.

  **Форма вызова [`curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3454):**

  ```lm2
  net\curl\curl_multi_get_handles(input_m)
  ```

  <a id="worked-capi_8a04cab82b5f6cf5"></a>
  **Пример на LMX · `curl_multi_get_handles`**

  Сохраним адрес, возвращённый `curl_multi_get_handles`, и проверим его перед обращением к данным.

  ```lm2
  @@net\curl\CURL: address := net\curl\curl_multi_get_handles(m)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: возвращает выделенный array всех handle, которые сейчас добавлены в handle multi. Последний элемент помечается pointer NULL. Если в multi не добавлено ни одного handle easy, function возвращает array, у которого уже первый элемент равен NULL.

  </details>

  **Реализация C:** [multi.c:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3916)

  Источник: [multi.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3447) · [multi.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_8a04cab82b5f6cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2631)

  Имя: curl_multi_get_offt()

  **Результат:** CULRM_OK или ошибка, когда значение невозможно получить.

  **Форма вызова [`curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2631):**

  ```lm2
  net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: извлекает числовое значение для перечислений `CURLMINFO_*`.

  </details>

  **Реализация C:** [multi.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3946)

  Источник: [multi.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2620) · [multi.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-492) · [Адаптер LMX: net.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2620)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_76cacf19caab702f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2721)

  Имя: curl_multi_info_read()

  **Результат:** pointer на заполненную структуру или NULL, если она не удалась или структуры закончились. Он также записывает количество сообщений, оставшихся в queue (после этого чтения) в виде integer, на которое указывает второй argument.

  **Форма вызова [`curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2721):**

  ```lm2
  net\curl\curl_multi_info_read(input_m input_msgs_in_queue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Спросите мультидескриптор, есть ли какие-либо сообщения/информация об отдельных передачах. Сообщения включают в себя такую ​​информацию, как error code передачи или факт завершения передачи. Более подробную информацию об этом также следует записать.

  Повторные вызовы этой function каждый раз возвращают новую структуру, пока не будет возвращена специальная структура "end of msgs" в качестве сигнала о том, что на данный момент получить больше нечего.

  Данные, на которые указывает возвращенный pointer, не сохраняются при вызове.
  curl_multi_cleanup().

  Структура 'CURLMsg' намеренно сделана простой и содержит только основные
  сведения. Для получения более подробных сведений в ней предоставляется
  соответствующий "transfer handle", который
  можно использовать в последующих вызовах curl_easy_getinfo()
  или аналогичных function. Смысл в том, чтобы не предоставлять приложениям сложные
  структуры: иначе в будущем неизбежно возникнут проблемы
  обратной совместимости.

  curl_multi_info_read()

  Эта function является основным способом для приложения multi/multi_socket выяснить, закончилась ли передача.

  </details>

  **Реализация C:** [multi.c:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3094)

  Источник: [multi.c:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3087) · [multi.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-231) · [Адаптер LMX: net.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4f4cb555673f7a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3318)

  Имя: curl_multi_init()

  **Результат:** новый handle CURLM для использования во всех function 'curl_multi'.

  **Фрагмент исходного примера:**

  ```c

  /* set the options (I left out a few, you get the point anyway) */
  curl_easy_setopt(curl, CURLOPT_URL, "https://www.example.com/");

  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3318):**

  ```lm2
  net\curl\curl_multi_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: инициализация использования многостилевого завитка

  </details>

  **Реализация C:** [multi.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-377)

  Источник: [multi.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:3311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3311) · [multi.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:3311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3311)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_75f95689eb694736).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2814)

  **Форма вызова [`curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2814):**

  ```lm2
  net\curl\curl_multi_notify_disable(input_m input_notification)
  ```

  **Реализация C:** [multi.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4226)

  Источник: [multi.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-551) · [Адаптер LMX: net.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2807)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cbe9e8522921dcf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2820)

  **Форма вызова [`curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2820):**

  ```lm2
  net\curl\curl_multi_notify_enable(input_m input_notification)
  ```

  **Реализация C:** [multi.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4214)

  Источник: [multi.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2807)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c0f53e28574d6bb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2735)

  Имя: curl_multi_perform()

  **Результат:** type CURLMcode, общий код нескольких ошибок. *обратите внимание*, что это возвращает только ошибки и т.д., касающиеся всего мультистека. Проблемы при отдельных передачах все равно могли возникнуть, даже если возвращается OK.

  **Фрагмент исходного примера:**

  ```c

  /* add the individual transfers */
  curl_multi_add_handle(multi, curl);

  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2735):**

  ```lm2
  net\curl\curl_multi_perform(input_m input_running_handles)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Когда приложение считает, что для Curl есть данные, оно вызывает эту function для чтения/записи всего, что есть в данный момент. Это возвращается, как только чтение и запись завершены. Эта function не требует, чтобы на самом деле были данные, доступные для чтения или чтобы данные могли быть записаны, ее можно вызвать. Он возвращает количество handle, которые все еще передают данные в integer pointer второго argument.

  </details>

  **Реализация C:** [multi.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2972)

  Источник: [multi.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-200) · [Адаптер LMX: net.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2725) · [multi.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_eaefb387b512de84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2790)

  Имя: curl_multi_poll()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
              (int)mresult);
      break;
    }

  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2790):**

  ```lm2
  net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Опрос всех файловых файлов в наборе CURLM, а также любых дополнительных файловых файлов, переданных function.

  </details>

  **Реализация C:** [multi.c:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1660)

  Источник: [multi.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2774) · [multi.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d0627e579b718477).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2685)

  Имя: curl_multi_remove_handle()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
          break;
        }

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  ```

  Адрес сервера задан в исходнике. Для HTTPS понадобится набор доверенных сертификатов. Лицензия примера — curl; COPYING retained.

  **Форма вызова [`curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2685):**

  ```lm2
  net\curl\curl_multi_remove_handle(input_m input_curl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: снова удаляет handle скручивания из мультистека.

  </details>

  **Реализация C:** [multi.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-884)

  Источник: [multi.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2668) · [multi.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_834406933edd29b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95)

  Имя: curl_multi_setopt()

  **Результат:** error code CURLM.

  **Форма вызова `curl_multi_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: устанавливает параметры для мульти-handle.

  </details>

  **Реализация C:** [multi.c:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  Источник: [multi.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-431) · [Описание LMX: base_curl.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-264) · [multi.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-438) · [Описание LMX: base_curl.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e68ae901e3f85f95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000)

  мы определяем curl_multi_socket() в общедоступном заголовке multi.h

  **Форма вызова `curl_multi_socket`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [multi.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3464)

  Источник: [multi.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3461) · [multi.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-317) · [Описание LMX: base_curl.lmx:266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_dcd9e803d8780000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2647)

  **Форма вызова [`curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2647):**

  ```lm2
  net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
  ```

  **Реализация C:** [multi.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3476)

  Источник: [multi.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:2636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2636)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_522636ed3c383508).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db)

  **Форма вызова `curl_multi_socket_all`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [multi.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3489)

  Источник: [multi.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-325) · [Описание LMX: base_curl.lmx:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2f751f4889c267db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L2004)

  Имя: curl_multi_strerror()

  **Результат:** pointer на сообщение об ошибке, завершающееся нулем.

  **Форма вызова [`curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L2004):**

  ```lm2
  net\curl\curl_multi_strerror(input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: function curl_multi_strerror можно использовать для преобразования значения CURLMcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

  </details>

  **Реализация C:** [strerror.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-326)

  Источник: [multi.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-262) · [Адаптер LMX: net.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1997) · [multi.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_27f1032fcae3c447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2750)

  Имя: curl_multi_timeout()

  **Результат:** error code CURLM.

  **Форма вызова [`curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2750):**

  ```lm2
  net\curl\curl_multi_timeout(input_m input_timeout_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Возвращает максимальное количество миллисекунд, в течение которых приложению разрешено ждать перед вызовом curl_multi_socket() или curl_multi_perform() (чтобы разрешить выполнение синхронизированных событий libcurl).

  </details>

  **Реализация C:** [multi.c:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3562)

  Источник: [multi.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2740) · [multi.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-343) · [Адаптер LMX: net.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5ce1f93c1fee37d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2802)

  Имя: curl_multi_wait()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2802):**

  ```lm2
  net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: Опрос всех файловых файлов в наборе CURLM, а также любых дополнительных файловых файлов, переданных function.

  </details>

  **Реализация C:** [multi.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1644)

  Источник: [multi.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2774) · [multi.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-171) · [Адаптер LMX: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ba9e42482d3e61cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2769)

  Имя: curl_multi_waitfds()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2769):**

  ```lm2
  net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: запросите у Curl fds для опроса. Приложение может использовать их для опроса.
  Мы хотим, чтобы curl_multi_perform() вызывался, как только один из них будет готов. Передача нулевого размера позволяет получить количество файловых файлов.

  </details>

  **Реализация C:** [multi.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1295)

  Источник: [multi.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2755) · [multi.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b5834e5ab3ef66e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3443)

  Имя: curl_multi_wakeup()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3443):**

  ```lm2
  net\curl\curl_multi_wakeup(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Описание: пробуждает спящий звонок curl_multi_poll.

  </details>

  **Реализация C:** [multi.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1676)

  Источник: [multi.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-191) · [Адаптер LMX: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3429) · [multi.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-198) · [Адаптер LMX: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_469c91b150b07d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Общие данные передач

Объект share объединяет выбранные данные между передачами и задаёт обработчики их блокировки.

`sh`, `option`, `varargs`, `error` — Sh хранит общие данные передач. Option выбирает вид общих данных либо callback синхронизации и определяет дополнительный аргумент. Error задаёт код для текстового описания.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3465)

  **Форма вызова [`curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3465):**

  ```lm2
  net\curl\curl_share_cleanup(input_sh)
  ```

  **Реализация C:** [curl_share.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-359)

  Источник: [curl.h:3111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3111) · [Адаптер LMX: net.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_688125b227f6fc79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3326)

  **Форма вызова [`curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3326):**

  ```lm2
  net\curl\curl_share_init()
  ```

  **Реализация C:** [curl_share.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-71)

  Источник: [curl.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3109) · [Адаптер LMX: net.lm2:3321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d160282d49209f43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8)

  **Форма вызова `curl_share_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [curl_share.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-194)

  Источник: [curl.h:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3110) · [Описание LMX: base_curl.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_81698f100422a8a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L2075)

  NAME curl_share_strerror()

  **Форма вызова [`curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L2075):**

  ```lm2
  net\curl\curl_share_strerror(input_error)
  ```

  <a id="worked-capi_1696662a194137b0"></a>
  **Пример на LMX · `curl_share_strerror`**

  Сохраним адрес, возвращённый `curl_share_strerror`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\curl\curl_share_strerror(givenError)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  function curl_share_strerror можно использовать для преобразования значения CURLSHcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

  </details>

  **Реализация C:** [strerror.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-385)

  Источник: [curl.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3262) · [Адаптер LMX: net.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2069) · [curl.h:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3271) · [Адаптер LMX: net.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1696662a194137b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl — соединение WebSocket. Recv заполняет buffer и возвращает число байтов через recv, метаданные frame — через metap. Send читает buflen байтов buffer_arg и возвращает sent. |
| `flags`, `fragsize`, `frame_len` | Flags задаёт тип frame и режим отправки. При CURLWS_OFFSET fragsize объявляет полный размер frame, передаваемого частями; frame_len задаёт размер payload для start_frame. Размеры измеряются в байтах. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3399)

  bit для bitmask CURLOPT_WS_OPTIONS:

  **Форма вызова [`curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3399):**

  ```lm2
  net\curl\curl_ws_meta(input_curl)
  ```

  <a id="worked-capi_c968663621a573d8"></a>
  **Пример на LMX · `curl_ws_meta`**

  Сохраним адрес, возвращённый `curl_ws_meta`, и проверим его перед обращением к данным.

  ```lm2
  const: @net\curl\struct_curl_ws_frame: address := net\curl\curl_ws_meta(curl)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C — варианты исходников:** [ws.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1948) · [ws.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2060)

  Источник: [websockets.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3393) · [websockets.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c968663621a573d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L3002)

  NAME curl_ws_recv()

  **Форма вызова [`curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L3002):**

  ```lm2
  net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Получает данные от соединения через веб-сокет. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

  </details>

  **Реализация C — варианты исходников:** [ws.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1596) · [ws.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2034)

  Источник: [websockets.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-47) · [Адаптер LMX: net.lm2:2987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2987) · [websockets.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-55) · [Адаптер LMX: net.lm2:2987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7269e28ba48a2bf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2952)

  NAME curl_ws_send()

  **Форма вызова [`curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2952):**

  ```lm2
  net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Отправляет данные через соединение через веб-сокет. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

  </details>

  **Реализация C — варианты исходников:** [ws.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1855) · [ws.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2046)

  Источник: [websockets.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:2936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2936) · [websockets.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:2936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bf206ba5de51853b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L3033)

  NAME curl_ws_start_frame()

  **Форма вызова [`curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L3033):**

  ```lm2
  net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание

  Буферизирует заголовок frame веб-сокета с заданными flag и длиной.
  Ошибки, когда предыдущий frame не завершен, например. добавлена ​​не вся payload.

  </details>

  **Реализация C — варианты исходников:** [ws.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1963) · [ws.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2066)

  Источник: [websockets.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3023) · [websockets.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9583a41df0c18242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Репозиторий: curl](https://github.com/curl/curl)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
