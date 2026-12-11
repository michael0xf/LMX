# Запросы HTTP

Запросы HTTP — библиотека llhttp.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\http`.

Парсер HTTP принимает последовательные части сообщения и вызывает callback для найденных элементов. Сначала инициализируют настройки и состояние, затем передают байты в execute; после окончания потока finish проверяет завершённость сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| llhttp | [Справка](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18282) | Пошаговый разбор HTTP-сообщений с явными настройками парсера и необязательными синхронными обработчиками. |

## Содержание

- [Разбор запросов и ответов](#purpose-parsing)
- [Допуски к заголовкам и телу](#purpose-messages)
- [Состояние и callback](#purpose-configuration)

<a id="purpose-parsing"></a>
## Разбор запросов и ответов

Execute продвигает разбор, а запросы состояния читают распознанный метод или код ответа.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `parser`, `p`, `endp`, `data`, `len` | S/parser хранит состояние разбора. Execute читает len байтов data; internal_execute получает диапазон p…endp с невключённой конечной границей. |
| `method`, `status` | Код HTTP-метода или status, для которого требуется текстовое имя. |

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L18427)

  **Форма вызова [`llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L18427):**

  ```lm2
  net\http\llhttp\llhttp__internal_execute(input_s input_p input_endp)
  ```

  **Реализация C:** [llhttp.c:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=ru#line-10162)

  Источник: [llhttp.h:43](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_f5f553635dd4a66a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp__internal_execute](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L43)

- [`net\http\llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L18455)

  Анализируйте полный или частичный запрос/ответ, вызывая по пути callback пользователя.

  **Форма вызова [`llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L18455):**

  ```lm2
  net\http\llhttp\llhttp_execute(input_parser input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если какой-либо из `llhttp_data_cb` возвращает errno, не равный `HPE_OK` - синтаксический анализ прерывается, и такая errno возвращается из `llhttp_execute()`. Если `HPE_PAUSED` использовался как ошибка, выполнение можно возобновить вызовом `llhttp_resume()`.

  В особом случае запроса/ответа CONNECT/Upgrade `HPE_PAUSED_UPGRADE` возвращается после полного анализа запроса/ответа. Если пользователь желает продолжить анализ, ему необходимо вызвать `llhttp_resume_after_upgrade()`.

  примечание: если эта function когда-либо вернет ошибку type, не связанную с паузой, она продолжится.
  возвращать одну и ту же ошибку при каждом последующем вызове до тех пор, пока не будет вызван `llhttp_init()`.

  </details>

  **Реализация C:** [api.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-125)

  Источник: [llhttp.h:662](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L662) · [llhttp.h:679](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_44faeddefb6da093).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_execute](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L679)

  <a id="scenario-http-request-in-pieces"></a>
  **Разобрать HTTP-запрос, разрезанный посередине заголовка**

  Подадим GET-запрос двумя частями: первая заканчивается на «Ho», вторая продолжает заголовок Host. Между частями сохраним один экземпляр парсера.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpRequestInPieces:
      return: int
      run:
          []char: first "GET /status HTTP/1.1\r\nHo"
          []char: second "st: localhost\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_REQUEST() @settings)
          if: net\http\llhttp_execute(@parser @first[0] length(first)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_execute(@parser @second[0] length(second)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_method(@parser) != LlhttpNative\HTTP_GET()
              return: 1
          if: net\http\llhttp_get_http_major(@parser) != 1 || net\http\llhttp_get_http_minor(@parser) != 1
              return: 1
          if: net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-request-in-pieces: ok")
          return: 0
  ```

  После второй части определяются метод GET и версия HTTP/1.1. Завершение входа успешно: последний перевод строки уже закрыл запрос.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.lm3&lang=ru&ref=main#line-1)

- [`net\http\llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L18657)

  **Форма вызова [`llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L18657):**

  ```lm2
  net\http\llhttp\llhttp_get_method(input_parser)
  ```

  **Реализация C:** [api.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-97)

  Источник: [llhttp.h:644](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_1dc35ecb7ae23818).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_method](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L644)

- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L18627)

  **Форма вызова [`llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L18627):**

  ```lm2
  net\http\llhttp\llhttp_get_status_code(input_parser)
  ```

  **Реализация C:** [api.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-101)

  Источник: [llhttp.h:647](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L647)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_64ca20ce939906db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_status_code](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L647)

  <a id="scenario-http-chunked-response"></a>
  **Отделить HTTP-кадр от порций транспортного потока**

  Разберём ответ 200 с chunked-кодированием тела «Wikipedia». Будем подавать по одному байту, чтобы границы чтения не совпадали с границами HTTP-порций.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpChunkedResponse:
      return: int
      run:
          []char: message "HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n4\r\nWiki\r\n5\r\npedia\r\n0\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_RESPONSE() @settings)
          size_t: count length(message)
          size_t: i 0
          while: i < count
              if: net\http\llhttp_execute(@parser @message[i] 1) != LlhttpNative\HPE_OK()
                  return: 1
              i += 1
          if: net\http\llhttp_get_status_code(@parser) != 200
              return: 1
          []char: following "HTTP/1.1 204 No Content\r\n\r\n"
          if: net\http\llhttp_execute(@parser @following[0] length(following)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_status_code(@parser) != 204
              return: 1
          if: net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-chunked-response: ok")
          return: 0
  ```

  Парсер принимает все байты, распознаёт завершающую нулевую порцию и код ответа 200. Следующий ответ 204 разбирается тем же парсером без его повторной инициализации.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.lm3&lang=ru&ref=main#line-1)

- [`net\http\llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L18352)

  Возвращает текстовое имя method HTTP.

  **Форма вызова [`llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L18352):**

  ```lm2
  net\http\llhttp\llhttp_method_name(input_method)
  ```

  <a id="worked-capi_ce7f75bb3e5c46ef"></a>
  **Пример на LMX · `llhttp_method_name`**

  Сохраним адрес, возвращённый `llhttp_method_name`, и проверим его перед обращением к данным.

  ```lm2
  const_char_ptr: address net\http\llhttp\llhttp_method_name(method)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [api.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-218)

  Источник: [llhttp.h:761](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L761) · [llhttp.h:763](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L763)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_ce7f75bb3e5c46ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_method_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L763)

- [`net\http\llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L18383)

  Возвращает текстовое имя статуса HTTP.

  **Форма вызова [`llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L18383):**

  ```lm2
  net\http\llhttp\llhttp_status_name(input_status)
  ```

  **Реализация C:** [api.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-227)

  Источник: [llhttp.h:765](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L765) · [llhttp.h:767](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_5d02424bac4b456d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_status_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L767)

<a id="purpose-messages"></a>
## Допуски к заголовкам и телу

Эти параметры управляют допусками парсера к формату заголовков и chunked-тела.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду заголовка/тела, ноль выключает его.

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L18468)

  Включает/отключает мягкую обработку конфликтующих заголовков `Transfer-Encoding` и `Content-Length` (отключено по умолчанию).

  **Форма вызова [`llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L18468):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_chunked_length(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если `Transfer-Encoding` присутствует вместе с `Content-Length`. Эта ошибка важна для предотвращения контрабанды запросов HTTP, но может быть менее желательной для небольшого количества случаев, связанных с устаревшими серверами.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-246)

  Источник: [llhttp.h:783](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L783) · [llhttp.h:795](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_cc46b76c10d86535).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_chunked_length](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L795)

- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L18482)

  Включает/выключает свободную обработку необычных символов в значениях заголовков.

  **Форма вызова [`llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L18482):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_header_value_relaxed(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RFC 9110  описывает NULL, CR  и LF как 'dangerous' и говорит, что они должны быть отклонены, в то время как другие управляющие символы - это просто 'invalid' и не рекомендуются, они явно разрешены другими стандартами (например, WHATWG Fetch) и на удивление широко используются в сети.

  Этот flag разрешает использовать эти «недопустимые, но распространенные» символы, стремясь максимизировать совместимость, не допуская каких-либо потенциально опасных сценариев.

  В отличие от `llhttp_set_lenient_headers()`, это не включает никаких других
  потенциально небезопасное поведение (например, допущение пробелов перед двоеточиями или после начальной строки).

  </details>

  **Реализация C:** [api.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-319)

  Источник: [llhttp.h:902](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L902) · [llhttp.h:917](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L917)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_2f65aff226b70296).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_header_value_relaxed](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L917)

- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L18489)

  Включает/отключает щадящий анализ значения заголовка (отключено по умолчанию).

  **Форма вызова [`llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L18489):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_headers(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мягкий синтаксический анализ отключает проверки token значений заголовков, расширяя поддержку протокола llhttp для клиентов/серверов, не соответствующих требованиям. Никакой `HPE_INVALID_HEADER_TOKEN` не будет возникать для неправильных значений заголовка, когда щадящий синтаксический анализ — "on".

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-237)

  Источник: [llhttp.h:769](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L769) · [llhttp.h:780](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_a16a82699c0d314d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_headers](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L780)

- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L18510)

  Включает/отключает мягкую обработку фрагментов, не разделенных с помощью CRLF.

  **Форма вызова [`llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L18510):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_crlf_after_chunk(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, когда после данных фрагмента CRLF отсутствует перед запуском нового фрагмента.
  С этим flag новый чанк может начаться сразу после предыдущего.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-295)

  Источник: [llhttp.h:878](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L878) · [llhttp.h:888](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_90ba1eeeada926c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_optional_crlf_after_chunk](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L888)

- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L18524)

  Включает/отключает мягкую обработку пробелов после размера чанка.

  **Форма вызова [`llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L18524):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(input_parser input_enabled)
  ```

  <a id="worked-capi_f59ed200d23fba79"></a>
  **Пример на LMX · `llhttp_set_lenient_spaces_after_chunk_size`**

  Вызовем `llhttp_set_lenient_spaces_after_chunk_size` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(parser enabled)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если после размера фрагмента следует один или несколько пробелов вместо CRLF или `;`.
  С этим flag эта проверка отключена.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-311)

  Источник: [llhttp.h:890](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L890) · [llhttp.h:900](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_f59ed200d23fba79).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_spaces_after_chunk_size](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L900)

<a id="purpose-configuration"></a>
## Состояние и callback

Настройки содержат callback, а состояние парсера хранит прогресс, версию сообщения и сведения об ошибке.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`s`, `parser`, `type`, `settings` — S/parser — создаваемое, сбрасываемое или освобождаемое состояние. Type выбирает запросы, ответы либо оба вида сообщений. Settings задаёт callbacks HTTP-событий; settings_init инициализирует этот набор.

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L18607)

  **Форма вызова [`llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L18607):**

  ```lm2
  net\http\llhttp\llhttp__internal_init(input_s)
  ```

  **Реализация C:** [llhttp.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=ru#line-1214)

  Источник: [llhttp.h:42](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_93d29046a33fa353).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp__internal_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L42)

- [`net\http\llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L18413)

  **Форма вызова [`llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L18413):**

  ```lm2
  net\http\llhttp\llhttp_alloc(input_type)
  ```

  **Реализация C:** [api.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-71)

  Источник: [llhttp.h:629](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_9dd697bdc2b0af17).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_alloc](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L629)

- [`net\http\llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L18676)

  **Форма вызова [`llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L18676):**

  ```lm2
  net\http\llhttp\llhttp_free(input_parser)
  ```

  **Реализация C:** [api.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-77)

  Источник: [llhttp.h:632](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_1a45d9420e948f62).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_free](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L632)

- [`net\http\llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L18552)

  Инициализируйте parser с определенным type и пользовательскими настройками.

  **Форма вызова [`llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L18552):**

  ```lm2
  net\http\llhttp\llhttp_init(input_parser input_type input_settings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: lifetime `settings` должно быть как минимум таким же, как lifetime `parser` здесь. На практике `settings` должна быть либо статической переменной, либо быть выделена с помощью `malloc`, `new`, etc.

  </details>

  **Реализация C:** [api.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-33)

  Источник: [llhttp.h:618](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L618) · [llhttp.h:625](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_81f11b0f8196b67b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L625)

- [`net\http\llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L18689)

  Сбросьте уже инициализированный parser обратно в начальное состояние, сохранив существующий type parser, настройки callback, пользовательские данные и flag щадящего режима.

  **Форма вызова [`llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L18689):**

  ```lm2
  net\http\llhttp\llhttp_reset(input_parser)
  ```

  <a id="worked-capi_131c4ec415023bfc"></a>
  **Пример на LMX · `llhttp_reset`**

  Вызовем `llhttp_reset` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_reset(parser)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [api.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-110)

  Источник: [llhttp.h:652](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L652) · [llhttp.h:656](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_131c4ec415023bfc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_reset](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L656)

- [`net\http\llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L18617)

  Инициализируйте object настроек

  **Форма вызова [`llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L18617):**

  ```lm2
  net\http\llhttp\llhttp_settings_init(input_settings)
  ```

  **Реализация C:** [api.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-130)

  Источник: [llhttp.h:658](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L658) · [llhttp.h:660](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_0d0f1e482e7441f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_settings_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L660)

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

`parser` хранит ошибку разбора и её позицию. `err` выбирает текстовое имя кода; `reason` задаёт пояснение ошибки.

- [`net\http\llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L18331)

  Возвращает текстовое имя error code

  **Форма вызова [`llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L18331):**

  ```lm2
  net\http\llhttp\llhttp_errno_name(input_err)
  ```

  **Реализация C:** [api.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-208)

  Источник: [llhttp.h:757](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L757) · [llhttp.h:759](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L759)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_e06e464571eb92f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_errno_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L759)

- [`net\http\llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L18597)

  Возвращает последнюю ошибку возврата

  **Форма вызова [`llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L18597):**

  ```lm2
  net\http\llhttp\llhttp_get_errno(input_parser)
  ```

  <a id="worked-capi_8c3ca10bcbee7957"></a>
  **Пример на LMX · `llhttp_get_errno`**

  Соберём входные данные для `llhttp_get_errno` в одном описании метода.

  ```lm2
  ReadLlhttpGetErrno:
      @net\http\llhttp\const_llhttp_t: parser
      return: net\http\llhttp\llhttp_errno_t
      run:
          return: net\http\llhttp\llhttp_get_errno(parser)
  ```

  При вызове `run` получим значение типа `llhttp_errno_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [api.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-188)

  Источник: [llhttp.h:729](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L729) · [llhttp.h:731](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_8c3ca10bcbee7957).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_errno](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L731)

  <a id="scenario-http-invalid-length"></a>
  **Отвергнуть неверную длину и начать новый разбор**

  Подадим запрос с Content-Length: cats, где вместо длины написано слово. После отказа сбросим состояние и подадим корректный запрос.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpInvalidLength:
      return: int
      run:
          []char: bad "POST / HTTP/1.1\r\nHost: local\r\nContent-Length: cats\r\n\r\n"
          []char: good "GET / HTTP/1.1\r\nHost: local\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_REQUEST() @settings)
          if: net\http\llhttp_execute(@parser @bad[0] length(bad)) != LlhttpNative\HPE_INVALID_CONTENT_LENGTH()
              return: 1
          if: net\http\llhttp_get_errno(@parser) != LlhttpNative\HPE_INVALID_CONTENT_LENGTH()
              return: 1
          if: net\http\llhttp_get_error_reason(@parser) = 0
              return: 1
          net\http\llhttp_reset(@parser)
          if: net\http\llhttp_execute(@parser @good[0] length(good)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_errno(@parser) != LlhttpNative\HPE_OK() || net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-invalid-length: ok")
          return: 0
  ```

  Первый разбор сообщает HPE_INVALID_CONTENT_LENGTH и причину ошибки. После reset новый запрос проходит; ошибка предыдущего сообщения не переносится в него.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.lm3&lang=ru&ref=main#line-1)

- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L18564)

  Возвращает pointer на последний проанализированный byte перед возвращенной ошибкой. pointer относится к argument `data` `llhttp_execute()`.

  **Форма вызова [`llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L18564):**

  ```lm2
  net\http\llhttp\llhttp_get_error_pos(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: этот method может быть полезен для подсчета количества проанализированных byte.

  </details>

  **Реализация C:** [api.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-203)

  Источник: [llhttp.h:749](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L749) · [llhttp.h:755](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_2652da1b85bbb3c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_error_pos](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L755)

- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18570)

  Возвращает устное объяснение последней возвращенной ошибки.

  **Форма вызова [`llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18570):**

  ```lm2
  net\http\llhttp\llhttp_get_error_reason(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. callback пользователя должен установить причину ошибки при возврате ошибки. Подробности см. в `llhttp_set_error_reason()`.

  </details>

  **Реализация C:** [api.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-193)

  Источник: [llhttp.h:733](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L733) · [llhttp.h:739](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_33af83e51fa6f6e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_error_reason](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L739)

- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18440)

  Присвойте словесное описание возвращенной ошибке. Должен вызываться в callback пользователя непосредственно перед возвратом ошибки.

  **Форма вызова [`llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18440):**

  ```lm2
  net\http\llhttp\llhttp_set_error_reason(input_parser input_reason)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. error code `HPE_USER` может быть полезен при callback пользователя.

  </details>

  **Реализация C:** [api.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-198)

  Источник: [llhttp.h:741](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L741) · [llhttp.h:747](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_0bae8ba3bb81dc31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_error_reason](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L747)

### Разбор и состояние HTTP

Парсер сохраняет прогресс между частями входа и сообщает о найденных элементах сообщения.

`parser` — текущее состояние HTTP parsing. Finish сообщает конец входа; pause/resume приостанавливает или продолжает разбор, resume_after_upgrade продолжает после protocol upgrade.

- [`net\http\llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L18638)

  Этот method следует вызывать, когда у другой стороны больше нет byte для отправки (например, при отключении читаемой стороны соединения TCP).

  **Форма вызова [`llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L18638):**

  ```lm2
  net\http\llhttp\llhttp_finish(input_parser)
  ```

  <a id="worked-capi_9dded0483d0a4c93"></a>
  **Пример на LMX · `llhttp_finish`**

  Соберём входные данные для `llhttp_finish` в одном описании метода.

  ```lm2
  ReadLlhttpFinish:
      @net\http\llhttp\llhttp_t: parser
      return: net\http\llhttp\llhttp_errno_t
      run:
          return: net\http\llhttp\llhttp_finish(parser)
  ```

  При вызове `run` получим значение типа `llhttp_errno_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запросы без `Content-Length` и других сообщений могут потребовать обработки всех входящих byte как части тела, вплоть до последнего byte соединения. Этот method вызовет callback `on_message_complete()`, если запрос был безопасно завершен. В противном случае будет возвращен error code.

  </details>

  **Реализация C:** [api.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-135)

  Источник: [llhttp.h:681](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L681) · [llhttp.h:690](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_9dded0483d0a4c93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_finish](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L690)

- [`net\http\llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L18682)

  Дальнейшие вызовы `llhttp_execute()` возвращают `HPE_PAUSED` и устанавливают соответствующую причину ошибки.

  **Форма вызова [`llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L18682):**

  ```lm2
  net\http\llhttp\llhttp_pause(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: не вызывайте это из callback пользователя! callback пользователя должны возвращать `HPE_PAUSED`, если требуется пауза.

  </details>

  **Реализация C:** [api.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-160)

  Источник: [llhttp.h:704](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L704) · [llhttp.h:711](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L711)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_9244f9399ac426ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_pause](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L711)

- [`net\http\llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L18696)

  Может быть вызван для возобновления выполнения после паузы в callback пользователя. Подробности см. в `llhttp_execute()` выше.

  **Форма вызова [`llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L18696):**

  ```lm2
  net\http\llhttp\llhttp_resume(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это только в том случае, если `llhttp_execute()` возвращает `HPE_PAUSED`.

  </details>

  **Реализация C:** [api.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-170)

  Источник: [llhttp.h:713](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L713) · [llhttp.h:719](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_e73446591ec4684b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_resume](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L719)

- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L18703)

  Может быть вызван для возобновления выполнения после паузы в callback пользователя. Подробности см. в `llhttp_execute()` выше.

  **Форма вызова [`llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L18703):**

  ```lm2
  net\http\llhttp\llhttp_resume_after_upgrade(input_parser)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это, только если `llhttp_execute()` возвращает `HPE_PAUSED_UPGRADE`.

  </details>

  **Реализация C:** [api.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-179)

  Источник: [llhttp.h:721](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L721) · [llhttp.h:727](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_da432670d3a41cd0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_resume_after_upgrade](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L727)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`parser` — обработанный HTTP parser; запросы читают из него версию, тип сообщения, upgrade и условия завершения тела.

- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L18647)

  **Форма вызова [`llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L18647):**

  ```lm2
  net\http\llhttp\llhttp_get_http_major(input_parser)
  ```

  **Реализация C:** [api.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-89)

  Источник: [llhttp.h:638](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_1a66d89f3f5099e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_http_major](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L638)

- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L18652)

  **Форма вызова [`llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L18652):**

  ```lm2
  net\http\llhttp\llhttp_get_http_minor(input_parser)
  ```

  **Реализация C:** [api.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-93)

  Источник: [llhttp.h:641](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_661b494a129065eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_http_minor](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L641)

- [`net\http\llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L18663)

  Некоторые геттеры необходимы для получения данных из parser

  **Форма вызова [`llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L18663):**

  ```lm2
  net\http\llhttp\llhttp_get_type(input_parser)
  ```

  <a id="worked-capi_a7b3dc8ff7a08572"></a>
  **Пример на LMX · `llhttp_get_type`**

  Сверим ответ `llhttp_get_type` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed net\http\llhttp\llhttp_get_type(parser)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-85)

  Источник: [api.c:83](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/src/api.c#L83) · [llhttp.h:635](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_a7b3dc8ff7a08572).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_type](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L635)

- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L18668)

  **Форма вызова [`llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L18668):**

  ```lm2
  net\http\llhttp\llhttp_get_upgrade(input_parser)
  ```

  **Реализация C:** [api.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-105)

  Источник: [llhttp.h:650](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_1ba55d8ab6952440).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_get_upgrade](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L650)

- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L18581)

  Возвращает `1`, если входящее сообщение анализируется до последнего byte и должно быть завершено путем вызова `llhttp_finish()` для EOF.

  **Форма вызова [`llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L18581):**

  ```lm2
  net\http\llhttp\llhttp_message_needs_eof(input_parser)
  ```

  **Реализация C:** [http.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=ru#line-129)

  Источник: [llhttp.h:692](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L692) · [llhttp.h:696](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_f7713a0b53f9415e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_message_needs_eof](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L696)

- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18587)

  Возвращает `1`, если после последнего успешно проанализированного сообщения могут быть какие-либо другие сообщения.

  **Форма вызова [`llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18587):**

  ```lm2
  net\http\llhttp\llhttp_should_keep_alive(input_parser)
  ```

  **Реализация C:** [http.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=ru#line-156)

  Источник: [llhttp.h:698](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L698) · [llhttp.h:702](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_340745d72b699f0f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_should_keep_alive](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L702)

<a id="example-capi_1a66d89f3f5099e5"></a>
#### Пример на LMX · `llhttp_get_http_major`

Разберём полностью запрос `GET` по HTTP/1.1. Прочитаем старший номер протокола, пока состояние разборщика относится к этому запросу.

```lm2
HttpSeries:
    @net\http\llhttp\llhttp_t: parser
    return: uint8_t
    run:
        return: net\http\llhttp\llhttp_get_http_major(parser)
```

Получим 1. Чтобы отличить 1.1 от 1.0, понадобится ещё и младший номер.

[`llhttp_get_http_major`](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_1a66d89f3f5099e5) · [Исходные данные](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L60)

**Практические примеры**

- [Отделить HTTP-кадр от порций транспортного потока](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#scenario-http-chunked-response)
- [Отвергнуть неверную длину и начать новый разбор](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#scenario-http-invalid-length)
- [Разобрать HTTP-запрос, разрезанный посередине заголовка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#scenario-http-request-in-pieces)

### Допуски к формату сообщения

Эти настройки разрешают конкретные отклонения от обычного формата HTTP-сообщения.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду сообщения, ноль выключает его.

- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L18475)

  Включает/отключает мягкую обработку дополнительных данных, полученных после завершения сообщения и отключения поддержки активности.

  **Форма вызова [`llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L18475):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_data_after_close(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку при получении дополнительных неожиданных данных, если сообщение содержит заголовок `Connection` со значением `close`.
  С этим flag лишние данные будут удалены без возникновения ошибки.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с отравлением. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-279)

  Источник: [llhttp.h:840](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L840) · [llhttp.h:851](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_ee52d82ef39b5ba7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_data_after_close](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L851)

- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18496)

  Включает/отключает мягкую обработку ответов на запросы `Connection: close` и HTTP/1.0 .

  **Форма вызова [`llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18496):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_keep_alive(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку (в строгом режиме) или отбрасывает (в свободном режиме) запрос/ответ HTTP после запроса/ответа с `Connection: close` и `Content-Length`. Это важно для предотвращения атак по отравлению cache, но может плохо взаимодействовать с устаревшими и небезопасными клиентами. С этим flag дополнительный запрос/ответ будет анализироваться нормально.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с отравлением. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-255)

  Источник: [llhttp.h:798](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L798) · [llhttp.h:811](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_20ccef48c479b0ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_keep_alive](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L811)

- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L18503)

  Включает/выключает щадящую обработку разделителей строк.

  **Форма вызова [`llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L18503):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_cr_before_lf(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если LF не предшествует CR при завершении строки запроса, строки состояния, заголовков, заголовка фрагмента или данных фрагмента.
  С этим flag для завершения таких разделов требуется только LF.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-303)

  Источник: [llhttp.h:865](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L865) · [llhttp.h:876](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L876)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_e62e46677a3b5632).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_optional_cr_before_lf](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L876)

- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L18517)

  Включает/отключает мягкую обработку неполных последовательностей CRLF.

  **Форма вызова [`llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L18517):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_lf_after_cr(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если за CR не следует LF при завершении строки запроса, строки состояния, заголовков или заголовка фрагмента.
  С этим flag для завершения таких разделов требуется только CR.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-287)

  Источник: [llhttp.h:853](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L853) · [llhttp.h:863](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_511bdfd169943041).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_optional_lf_after_cr](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L863)

- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L18531)

  Включает/отключает мягкую обработку заголовка `Transfer-Encoding`.

  **Форма вызова [`llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L18531):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_transfer_encoding(input_parser input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если `Transfer-Encoding` имеет значение `chunked` и другое значение после него (либо в одном заголовке, либо в нескольких заголовках, значения которых внутренне объединены с помощью `, `).
  Спецификация требует, чтобы это надежно определяло размер тела запроса и, таким образом, предотвращало его контрабанду.
  С этим flag дополнительное значение будет анализироваться нормально.

  **Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-263)

  Источник: [llhttp.h:813](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L813) · [llhttp.h:826](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L826)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_fcf723fd88c9d9c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_transfer_encoding](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L826)

- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L18538)

  Включает/отключает мягкую обработку версии HTTP.

  **Форма вызова [`llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L18538):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_version(input_parser input_enabled)
  ```

  <a id="worked-capi_7b71ad9fa2ab275f"></a>
  **Пример на LMX · `llhttp_set_lenient_version`**

  Вызовем `llhttp_set_lenient_version` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_set_lenient_version(parser enabled)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно `llhttp` выдает ошибку, если версия HTTP в строке запроса или состояния отличается от `0.9`, `1.0`, `1.1`  или `2.0`.
  С этим flag недопустимое значение будет анализироваться обычным образом.

  **Включение этого flag может создать проблему безопасности, поскольку вы разрешите неподдерживаемые версии HTTP. используйте WITH осторожно!**

  </details>

  **Реализация C:** [api.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-271)

  Источник: [llhttp.h:828](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L828) · [llhttp.h:838](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L838)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#method-capi_7b71ad9fa2ab275f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Репозиторий: llhttp: llhttp_set_lenient_version](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L838)

[Все группы операторов](../operators.ru.md)
