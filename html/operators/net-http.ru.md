# Запросы HTTP

Запросы HTTP — библиотека llhttp.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\http`.

Парсер HTTP принимает последовательные части сообщения и вызывает callback для найденных элементов. Сначала инициализируют настройки и состояние, затем передают байты в execute; после окончания потока finish проверяет завершённость сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| llhttp | [Справка](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L14812) | Пошаговый разбор HTTP-сообщений с явными настройками парсера и необязательными синхронными обработчиками. |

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

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L14912)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp__internal_execute(s := input_s; p := input_p; endp := input_endp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:43](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f5f553635dd4a66a).

- [`net\http\llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L14954)

  Parse full or partial request/response, invoking user callbacks along the way.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_execute(parser := input_parser; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:662](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L662) · [llhttp.h:679](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_44faeddefb6da093).

- [`net\http\llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L15088)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_method(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:644](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1dc35ecb7ae23818).

- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L15108)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_status_code(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:647](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L647)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_64ca20ce939906db).

- [`net\http\llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L14832)

  Returns textual name of HTTP method

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_method_name(method := input_method)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:761](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L761) · [llhttp.h:763](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L763)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_ce7f75bb3e5c46ef).

- [`net\http\llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L14843)

  Returns textual name of HTTP status

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_status_name(status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:765](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L765) · [llhttp.h:767](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_5d02424bac4b456d).

<a id="purpose-messages"></a>
## Допуски к заголовкам и телу

Эти параметры управляют допусками парсера к формату заголовков и chunked-тела.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду заголовка/тела, ноль выключает его.

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L14967)

  Enables/disables lenient handling of conflicting `Transfer-Encoding` and `Content-Length` headers (disabled by default).

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_chunked_length(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:783](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L783) · [llhttp.h:795](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_cc46b76c10d86535).

- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L14981)

  Enables/disables relaxed handling of unusual characters in header values.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_header_value_relaxed(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:902](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L902) · [llhttp.h:917](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L917)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_2f65aff226b70296).

- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L14988)

  Enables/disables lenient header value parsing (disabled by default).

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_headers(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:769](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L769) · [llhttp.h:780](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_a16a82699c0d314d).

- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L15009)

  Enables/disables lenient handling of chunks not separated via CRLF.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_crlf_after_chunk(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:878](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L878) · [llhttp.h:888](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_90ba1eeeada926c5).

- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L15023)

  Enables/disables lenient handling of spaces after chunk size.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:890](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L890) · [llhttp.h:900](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f59ed200d23fba79).

<a id="purpose-configuration"></a>
## Состояние и callback

Настройки содержат callback, а состояние парсера хранит прогресс, версию сообщения и сведения об ошибке.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`s`, `parser`, `type`, `settings` — S/parser — создаваемое, сбрасываемое или освобождаемое состояние. Type выбирает запросы, ответы либо оба вида сообщений. Settings задаёт callbacks HTTP-событий; settings_init инициализирует этот набор.

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L15047)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp__internal_init(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:42](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_93d29046a33fa353).

- [`net\http\llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L14853)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_alloc(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:629](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9dd697bdc2b0af17).

- [`net\http\llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L15116)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_free(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:632](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1a45d9420e948f62).

- [`net\http\llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L14926)

  Initialize the parser with specific type and user settings.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_init(parser := input_parser; type := input_type; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:618](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L618) · [llhttp.h:625](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_81f11b0f8196b67b).

- [`net\http\llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L15129)

  Reset an already initialized parser back to the start state, preserving the existing parser type, callback settings, user data, and lenient flags.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_reset(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:652](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L652) · [llhttp.h:656](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_131c4ec415023bfc).

- [`net\http\llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L15057)

  Initialize the settings object

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_settings_init(settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:658](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L658) · [llhttp.h:660](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_0d0f1e482e7441f8).

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

`parser` хранит ошибку разбора и её позицию. `err` выбирает текстовое имя кода; `reason` задаёт пояснение ошибки.

- [`net\http\llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L14821)

  Returns textual name of error code

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_errno_name(err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:757](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L757) · [llhttp.h:759](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L759)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e06e464571eb92f6).

- [`net\http\llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L14864)

  Returns the latest return error

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_errno(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:729](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L729) · [llhttp.h:731](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_8c3ca10bcbee7957).

- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L14875)

  Returns the pointer to the last parsed byte before the returned error. The pointer is relative to the `data` argument of `llhttp_execute()`.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_error_pos(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:749](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L749) · [llhttp.h:755](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_2652da1b85bbb3c2).

- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L14881)

  Returns the verbal explanation of the latest returned error.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_error_reason(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:733](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L733) · [llhttp.h:739](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_33af83e51fa6f6e4).

- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L14939)

  Assign verbal description to the returned error. Must be called in user callbacks right before returning the errno.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_error_reason(parser := input_parser; reason := input_reason)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:741](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L741) · [llhttp.h:747](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_0bae8ba3bb81dc31).

### Разбор и состояние HTTP

Парсер сохраняет прогресс между частями входа и сообщает о найденных элементах сообщения.

`parser` — текущее состояние HTTP parsing. Finish сообщает конец входа; pause/resume приостанавливает или продолжает разбор, resume_after_upgrade продолжает после protocol upgrade.

- [`net\http\llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L15069)

  This method should be called when the other side has no further bytes to send (e.g. shutdown of readable side of the TCP connection.)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_finish(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:681](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L681) · [llhttp.h:690](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9dded0483d0a4c93).

- [`net\http\llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L15122)

  Make further calls of `llhttp_execute()` return `HPE_PAUSED` and set appropriate error reason.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_pause(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:704](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L704) · [llhttp.h:711](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L711)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9244f9399ac426ee).

- [`net\http\llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L15136)

  Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_resume(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:713](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L713) · [llhttp.h:719](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e73446591ec4684b).

- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L15143)

  Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_resume_after_upgrade(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:721](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L721) · [llhttp.h:727](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_da432670d3a41cd0).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`parser` — обработанный HTTP parser; запросы читают из него версию, тип сообщения, upgrade и условия завершения тела.

- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L15078)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_http_major(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:638](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1a66d89f3f5099e5).

- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L15083)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_http_minor(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:641](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_661b494a129065eb).

- [`net\http\llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L15094)

  Some getters required to get stuff from the parser

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_type(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [api.c:83](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/src/api.c#L83) · [llhttp.h:635](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_a7b3dc8ff7a08572).

- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L15099)

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_get_upgrade(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:650](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1ba55d8ab6952440).

- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L14892)

  Returns `1` if the incoming message is parsed until the last byte, and has to be completed by calling `llhttp_finish()` on EOF

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_message_needs_eof(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:692](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L692) · [llhttp.h:696](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f7713a0b53f9415e).

- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L14898)

  Returns `1` if there might be any other messages following the last that was successfully parsed.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_should_keep_alive(parser := input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:698](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L698) · [llhttp.h:702](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_340745d72b699f0f).

<a id="example-capi_1a66d89f3f5099e5"></a>
#### Шаблон вызова: `net\http\llhttp_get_http_major`

Чтение старшего номера версии HTTP, равного 1, после разбора полного запроса GET HTTP/1.1.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.llhttp_t: parser
        return: c.uint8_t
        run:
            return: net\http\llhttp_get_http_major(parser := parser)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Live LLHTTP request parser after successful llhttp_execute of ASCII "GET / HTTP/1.1\r\nHost: example\r\n\r\n" using initialized settings. |

Условия этого примера:

- The fixture checks HPE_OK before inspecting version fields and keeps parser settings/callbacks live through parsing.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Допуски к формату сообщения

Эти настройки разрешают конкретные отклонения от обычного формата HTTP-сообщения.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду сообщения, ноль выключает его.

- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L14974)

  Enables/disables lenient handling of additional data received after a message ends and keep-alive is disabled.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_data_after_close(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:840](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L840) · [llhttp.h:851](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_ee52d82ef39b5ba7).

- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L14995)

  Enables/disables lenient handling of `Connection: close` and HTTP/1.0 requests responses.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_keep_alive(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:798](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L798) · [llhttp.h:811](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_20ccef48c479b0ae).

- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L15002)

  Enables/disables lenient handling of line separators.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_cr_before_lf(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:865](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L865) · [llhttp.h:876](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L876)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e62e46677a3b5632).

- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L15016)

  Enables/disables lenient handling of incomplete CRLF sequences.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_lf_after_cr(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:853](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L853) · [llhttp.h:863](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_511bdfd169943041).

- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L15030)

  Enables/disables lenient handling of `Transfer-Encoding` header.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_transfer_encoding(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:813](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L813) · [llhttp.h:826](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L826)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_fcf723fd88c9d9c8).

- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L15037)

  Enables/disables lenient handling of HTTP version.

  **Форма вызова:**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_version(parser := input_parser; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [llhttp.h:828](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L828) · [llhttp.h:838](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L838)

  [Полная справка](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_7b71ad9fa2ab275f).

[Все группы операторов](../operators.ru.md)
