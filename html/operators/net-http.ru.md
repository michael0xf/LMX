# Запросы HTTP

Запросы HTTP — библиотека llhttp.

[Все группы операторов](../operators.ru.md)

Группа: `net\http`.

Парсер HTTP принимает последовательные части сообщения и вызывает callback для найденных элементов. Сначала инициализируют настройки и состояние, затем передают байты в execute; после окончания потока finish проверяет завершённость сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| llhttp | [Справка](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/http_parser_llhttp.lm3) | Пошаговый разбор HTTP-сообщений с явными настройками парсера и необязательными синхронными обработчиками. |

## Содержание

- [Разбор запросов и ответов](#purpose-parsing)
- [Допуски к заголовкам и телу](#purpose-messages)
- [Состояние и callback](#purpose-configuration)

<a id="purpose-parsing"></a>
## Разбор запросов и ответов

Execute продвигает разбор, а запросы состояния читают распознанный метод или код ответа.

- `net\http\llhttp__internal_execute`
- `net\http\llhttp_execute`
- `net\http\llhttp_get_method`
- `net\http\llhttp_get_status_code`
- `net\http\llhttp_method_name`
- `net\http\llhttp_status_name`

<a id="purpose-messages"></a>
## Допуски к заголовкам и телу

Эти параметры управляют допусками парсера к формату заголовков и chunked-тела.

- `net\http\llhttp_set_lenient_chunked_length`
- `net\http\llhttp_set_lenient_header_value_relaxed`
- `net\http\llhttp_set_lenient_headers`
- `net\http\llhttp_set_lenient_optional_crlf_after_chunk`
- `net\http\llhttp_set_lenient_spaces_after_chunk_size`

<a id="purpose-configuration"></a>
## Состояние и callback

Настройки содержат callback, а состояние парсера хранит прогресс, версию сообщения и сведения об ошибке.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\http\llhttp__internal_init`
- `net\http\llhttp_alloc`
- `net\http\llhttp_free`
- `net\http\llhttp_init`
- `net\http\llhttp_reset`
- `net\http\llhttp_settings_init`

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

- `net\http\llhttp_errno_name`
- `net\http\llhttp_get_errno`
- `net\http\llhttp_get_error_pos`
- `net\http\llhttp_get_error_reason`
- `net\http\llhttp_set_error_reason`

### Разбор и состояние HTTP

Парсер сохраняет прогресс между частями входа и сообщает о найденных элементах сообщения.

- `net\http\llhttp_finish`
- `net\http\llhttp_pause`
- `net\http\llhttp_resume`
- `net\http\llhttp_resume_after_upgrade`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\http\llhttp_get_http_major`
- `net\http\llhttp_get_http_minor`
- `net\http\llhttp_get_type`
- `net\http\llhttp_get_upgrade`
- `net\http\llhttp_message_needs_eof`
- `net\http\llhttp_should_keep_alive`

<a id="example-capi_1a66d89f3f5099e5"></a>
#### Пример: `net\http\llhttp_get_http_major`

Чтение старшей версии HTTP, равной 1, после разбора полного запроса GET HTTP/1.1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_http_parser_llhttp\capi_1a66d89f3f5099e5(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Живой парсер запросов LLHTTP после успешного `llhttp_execute` для ASCII-текста `"GET / HTTP/1.1\r\nHost: example\r\n\r\n"` с инициализированными настройками. |

Условия примера:

- Перед чтением полей версии пример проверяет `HPE_OK`; настройки парсера и callback остаются живыми на всё время разбора.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L61)


### Допуски к формату сообщения

Эти настройки разрешают конкретные отклонения от обычного формата HTTP-сообщения.

- `net\http\llhttp_set_lenient_data_after_close`
- `net\http\llhttp_set_lenient_keep_alive`
- `net\http\llhttp_set_lenient_optional_cr_before_lf`
- `net\http\llhttp_set_lenient_optional_lf_after_cr`
- `net\http\llhttp_set_lenient_transfer_encoding`
- `net\http\llhttp_set_lenient_version`

[Все группы операторов](../operators.ru.md)
