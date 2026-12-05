# Запросы HTTP

Запросы HTTP — библиотека llhttp.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\http`.

Парсер HTTP принимает последовательные части сообщения и вызывает callback для найденных элементов. Сначала инициализируют настройки и состояние, затем передают байты в execute; после окончания потока finish проверяет завершённость сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| llhttp | [Справка](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19346) | Пошаговый разбор HTTP-сообщений с явными настройками парсера и необязательными синхронными обработчиками. |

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

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L19594)
- [`net\http\llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L19429)
- [`net\http\llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L19516)
- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L19521)
- [`net\http\llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L19450)
- [`net\http\llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L19460)

<a id="purpose-messages"></a>
## Допуски к заголовкам и телу

Эти параметры управляют допусками парсера к формату заголовков и chunked-тела.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду заголовка/тела, ноль выключает его.

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L19353)
- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L19363)
- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L19368)
- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L19383)
- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L19393)

<a id="purpose-configuration"></a>
## Состояние и callback

Настройки содержат callback, а состояние парсера хранит прогресс, версию сообщения и сведения об ошибке.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`s`, `parser`, `type`, `settings` — S/parser — создаваемое, сбрасываемое или освобождаемое состояние. Type выбирает запросы, ответы либо оба вида сообщений. Settings задаёт callbacks HTTP-событий; settings_init инициализирует этот набор.

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L19582)
- [`net\http\llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19470)
- [`net\http\llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L19486)
- [`net\http\llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L19416)
- [`net\http\llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L19546)
- [`net\http\llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L19604)

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

`parser` хранит ошибку разбора и её позицию. `err` выбирает текстовое имя кода; `reason` задаёт пояснение ошибки.

- [`net\http\llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L19440)
- [`net\http\llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L19491)
- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L19496)
- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L19501)
- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L19572)

### Разбор и состояние HTTP

Парсер сохраняет прогресс между частями входа и сообщает о найденных элементах сообщения.

`parser` — текущее состояние HTTP parsing. Finish сообщает конец входа; pause/resume приостанавливает или продолжает разбор, resume_after_upgrade продолжает после protocol upgrade.

- [`net\http\llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L19481)
- [`net\http\llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L19541)
- [`net\http\llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L19551)
- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19556)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`parser` — обработанный HTTP parser; запросы читают из него версию, тип сообщения, upgrade и условия завершения тела.

- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L19506)
- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L19511)
- [`net\http\llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L19526)
- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19531)
- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L19536)
- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L19561)

<a id="example-capi_1a66d89f3f5099e5"></a>
#### Пример: `net\http\llhttp_get_http_major`

Чтение старшей версии HTTP, равной 1, после разбора полного запроса GET HTTP/1.1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\http\llhttp\prepared\llhttp_get_http_major(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Живой парсер запросов LLHTTP после успешного `llhttp_execute` для ASCII-текста `"GET / HTTP/1.1\r\nHost: example\r\n\r\n"` с инициализированными настройками. |

Условия примера:

- Перед чтением полей версии пример проверяет `HPE_OK`; настройки парсера и callback остаются живыми на всё время разбора.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L62)


### Допуски к формату сообщения

Эти настройки разрешают конкретные отклонения от обычного формата HTTP-сообщения.

`parser` — настраиваемый HTTP parser; ненулевой `enabled` включает допуск к указанному в имени setter виду сообщения, ноль выключает его.

- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L19358)
- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L19373)
- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L19378)
- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L19388)
- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L19398)
- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L19403)

[Все группы операторов](../operators.ru.md)
