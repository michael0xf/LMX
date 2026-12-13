# http_parser:llhttp — справка по методам

Закреплённая версия исходников: `9.4.4`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `llhttp_get_http_major`

Разберём полностью запрос `GET` по HTTP/1.1. Прочитаем старший номер протокола, пока состояние разборщика относится к этому запросу.

```lm2
HttpSeries:
    @net\http\llhttp\llhttp_t: parser
    return: uint8_t
    run:
        return: net\http\llhttp\llhttp_get_http_major(parser)
```

Получим 1. Чтобы отличить 1.1 от 1.0, понадобится ещё и младший номер.

[`llhttp_get_http_major`](#method-capi_1a66d89f3f5099e5)

## Практические примеры

- [Отделить HTTP-кадр от порций транспортного потока](#scenario-http-chunked-response)
- [Отвергнуть неверную длину и начать новый разбор](#scenario-http-invalid-length)
- [Разобрать HTTP-запрос, разрезанный посередине заголовка](#scenario-http-request-in-pieces)

## Примеры вызовов

[`llhttp_finish`](#worked-capi_9dded0483d0a4c93) · [`llhttp_get_errno`](#worked-capi_8c3ca10bcbee7957) · [`llhttp_get_type`](#worked-capi_a7b3dc8ff7a08572) · [`llhttp_method_name`](#worked-capi_ce7f75bb3e5c46ef)

[`llhttp_reset`](#worked-capi_131c4ec415023bfc) · [`llhttp_set_lenient_spaces_after_chunk_size`](#worked-capi_f59ed200d23fba79) · [`llhttp_set_lenient_version`](#worked-capi_7b71ad9fa2ab275f)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_f5f553635dd4a66a"></a>
## `llhttp__internal_execute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@llhttp__internal_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `p` | `const: @char` | Начало или текущая позиция входного диапазона байтов, обрабатываемого сгенерированным анализатором HTTP. † |
| `endp` | `const: @char` | Указатель сразу после конца доступного входного диапазона HTTP. † |

**Тип результата LMX:** `int`.

```c
int llhttp__internal_execute ( llhttp__internal_t * s , const char * p , const char * endp )
```

**Нативный результат:** `int`.

**Форма вызова [`llhttp__internal_execute`](../net.lm2#L18884):**

```lm2
net\http\llhttp\llhttp__internal_execute(input_s input_p input_endp)
```

**Реализация C:** [llhttp.c:10162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=ru#line-10162)

Источник: [llhttp.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-43) · [Адаптер LMX: net.lm2:18875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18875)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:43 (llhttp: llhttp__internal_execute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-43) · [Адаптер LMX: net.lm2:18875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18875)


<a id="method-capi_93d29046a33fa353"></a>
## `llhttp__internal_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@llhttp__internal_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `int`.

```c
int llhttp__internal_init ( llhttp__internal_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`llhttp__internal_init`](../net.lm2#L19090):**

```lm2
net\http\llhttp\llhttp__internal_init(input_s)
```

**Реализация C:** [llhttp.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=ru#line-1214)

Источник: [llhttp.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-42) · [Адаптер LMX: net.lm2:19084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19084)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:42 (llhttp: llhttp__internal_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-42) · [Адаптер LMX: net.lm2:19084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19084)


<a id="method-capi_9dd697bdc2b0af17"></a>
## `llhttp_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `llhttp_type_t` | Режим разбора HTTP-запросов, ответов или автоматического распознавания обоих видов сообщений. † |

**Тип результата LMX:** `@llhttp_t`.

```c
LLHTTP_EXPORT llhttp_t * llhttp_alloc ( llhttp_type_t type )
```

**Нативный результат:** `llhttp_t *`.

**Форма вызова [`llhttp_alloc`](../net.lm2#L18870):**

```lm2
net\http\llhttp\llhttp_alloc(input_type)
```

**Реализация C:** [api.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-71)

Источник: [llhttp.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-629) · [Адаптер LMX: net.lm2:18865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18865)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:629 (llhttp: llhttp_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-629) · [Адаптер LMX: net.lm2:18865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18865)


<a id="method-capi_e06e464571eb92f6"></a>
## `llhttp_errno_name`

Возвращает текстовое имя error code

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `llhttp_errno_t` | Значение перечисления ошибок разборщика, диагностическое имя которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_errno_name ( llhttp_errno_t err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`llhttp_errno_name`](../net.lm2#L18778):**

```lm2
net\http\llhttp\llhttp_errno_name(input_err)
```

**Реализация C:** [api.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-208)

Источник: [llhttp.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-757) · [Адаптер LMX: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18772) · [llhttp.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-759) · [Адаптер LMX: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18772) · [llhttp.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-757) · [Адаптер LMX: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18772)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:759 (llhttp: llhttp_errno_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-759) · [Адаптер LMX: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18772)


<a id="method-capi_44faeddefb6da093"></a>
## `llhttp_execute`

Анализируйте полный или частичный запрос/ответ, вызывая по пути callback пользователя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `data` | `const: @char` | Очередная часть сырых байтов HTTP-сообщения для разбора. † |
| `len` | `size_t` | Длина переданной части HTTP-ввода в байтах. † |

**Тип результата LMX:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_execute ( llhttp_t * parser , const char * data , size_t len )
```

**Нативный результат:** `llhttp_errno_t`.

**Форма вызова [`llhttp_execute`](../net.lm2#L18914):**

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

**Реализация C:** [api.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-125)

Источник: [llhttp.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18903) · [llhttp.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-679) · [Адаптер LMX: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18903) · [llhttp.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18903)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:679 (llhttp: llhttp_execute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-679) · [Адаптер LMX: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18903)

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
        []char:
            first := "GET /status HTTP/1.1\r\nHo"
            second := "st: localhost\r\n\r\n"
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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_9dded0483d0a4c93"></a>
## `llhttp_finish`

Этот method следует вызывать, когда у другой стороны больше нет byte для отправки (например, при отключении читаемой стороны соединения TCP).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_finish ( llhttp_t * parser )
```

**Нативный результат:** `llhttp_errno_t`.

**Форма вызова [`llhttp_finish`](../net.lm2#L19124):**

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

**Реализация C:** [api.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-135)

Источник: [llhttp.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-681) · [Адаптер LMX: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19116) · [llhttp.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-690) · [Адаптер LMX: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19116) · [llhttp.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-681) · [Адаптер LMX: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19116)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:690 (llhttp: llhttp_finish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-690) · [Адаптер LMX: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19116)


<a id="method-capi_1a45d9420e948f62"></a>
## `llhttp_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

```c
LLHTTP_EXPORT void llhttp_free ( llhttp_t * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_free`](../net.lm2#L19168):**

```lm2
net\http\llhttp\llhttp_free(input_parser)
```

**Реализация C:** [api.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-77)

Источник: [llhttp.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-632) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:632 (llhttp: llhttp_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-632) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)


<a id="method-capi_8c3ca10bcbee7957"></a>
## `llhttp_get_errno`

Возвращает последнюю ошибку возврата

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `const: @llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_get_errno ( const llhttp_t * parser )
```

**Нативный результат:** `llhttp_errno_t`.

**Форма вызова [`llhttp_get_errno`](../net.lm2#L19079):**

```lm2
net\http\llhttp\llhttp_get_errno(input_parser)
```

<a id="worked-capi_8c3ca10bcbee7957"></a>
**Пример на LMX · `llhttp_get_errno`**

Соберём входные данные для `llhttp_get_errno` в одном описании метода.

```lm2
ReadLlhttpGetErrno:
    const: @net\http\llhttp\llhttp_t: parser
    return: net\http\llhttp\llhttp_errno_t
    run:
        return: net\http\llhttp\llhttp_get_errno(parser)
```

При вызове `run` получим значение типа `llhttp_errno_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [api.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-188)

Источник: [llhttp.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-729) · [Адаптер LMX: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19072) · [llhttp.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19072) · [llhttp.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-729) · [Адаптер LMX: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19072)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:731 (llhttp: llhttp_get_errno)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19072)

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
        []char:
            bad := "POST / HTTP/1.1\r\nHost: local\r\nContent-Length: cats\r\n\r\n"
            good := "GET / HTTP/1.1\r\nHost: local\r\n\r\n"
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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_2652da1b85bbb3c2"></a>
## `llhttp_get_error_pos`

Возвращает pointer на последний проанализированный byte перед возвращенной ошибкой. pointer относится к argument `data` `llhttp_execute()`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `const: @llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_pos ( const llhttp_t * parser )
```

**Нативный результат:** `const char *`.

**Форма вызова [`llhttp_get_error_pos`](../net.lm2#L19042):**

```lm2
net\http\llhttp\llhttp_get_error_pos(input_parser)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание: этот method может быть полезен для подсчета количества проанализированных byte.

</details>

**Реализация C:** [api.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-203)

Источник: [llhttp.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034) · [llhttp.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-755) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034) · [llhttp.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:755 (llhttp: llhttp_get_error_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-755) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034)


<a id="method-capi_33af83e51fa6f6e4"></a>
## `llhttp_get_error_reason`

Возвращает устное объяснение последней возвращенной ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `const: @llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_reason ( const llhttp_t * parser )
```

**Нативный результат:** `const char *`.

**Форма вызова [`llhttp_get_error_reason`](../net.lm2#L19049):**

```lm2
net\http\llhttp\llhttp_get_error_reason(input_parser)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. callback пользователя должен установить причину ошибки при возврате ошибки. Подробности см. в `llhttp_set_error_reason()`.

</details>

**Реализация C:** [api.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-193)

Источник: [llhttp.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-733) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034) · [llhttp.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-739) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034) · [llhttp.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-733) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:739 (llhttp: llhttp_get_error_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-739) · [Адаптер LMX: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19034)


<a id="method-capi_1a66d89f3f5099e5"></a>
## `llhttp_get_http_major`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_http_major ( llhttp_t * parser )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`llhttp_get_http_major`](../net.lm2#L19134):**

```lm2
net\http\llhttp\llhttp_get_http_major(input_parser)
```

**Реализация C:** [api.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-89)

Источник: [llhttp.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-638) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:638 (llhttp: llhttp_get_http_major)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-638) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)


<a id="method-capi_661b494a129065eb"></a>
## `llhttp_get_http_minor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_http_minor ( llhttp_t * parser )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`llhttp_get_http_minor`](../net.lm2#L19140):**

```lm2
net\http\llhttp\llhttp_get_http_minor(input_parser)
```

**Реализация C:** [api.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-93)

Источник: [llhttp.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-641) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:641 (llhttp: llhttp_get_http_minor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-641) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)


<a id="method-capi_1dc35ecb7ae23818"></a>
## `llhttp_get_method`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_method ( llhttp_t * parser )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`llhttp_get_method`](../net.lm2#L19146):**

```lm2
net\http\llhttp\llhttp_get_method(input_parser)
```

**Реализация C:** [api.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-97)

Источник: [llhttp.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-644) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:644 (llhttp: llhttp_get_method)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-644) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)


<a id="method-capi_64ca20ce939906db"></a>
## `llhttp_get_status_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `int`.

```c
LLHTTP_EXPORT int llhttp_get_status_code ( llhttp_t * parser )
```

**Нативный результат:** `int`.

**Форма вызова [`llhttp_get_status_code`](../net.lm2#L19112):**

```lm2
net\http\llhttp\llhttp_get_status_code(input_parser)
```

**Реализация C:** [api.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-101)

Источник: [llhttp.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-647) · [Адаптер LMX: net.lm2:19106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19106)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:647 (llhttp: llhttp_get_status_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-647) · [Адаптер LMX: net.lm2:19106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19106)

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
        []char: message := "HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n4\r\nWiki\r\n5\r\npedia\r\n0\r\n\r\n"
        net\http\llhttp\llhttp_t: parser
        net\http\llhttp\llhttp_settings_t: settings
        net\http\llhttp_settings_init(@settings)
        net\http\llhttp_init(@parser LlhttpNative\HTTP_RESPONSE() @settings)
        size_t:
            count := length(message)
            i := 0
        while: i < count
            if: net\http\llhttp_execute(@parser @message[i] 1) != LlhttpNative\HPE_OK()
                return: 1
            i += 1
        if: net\http\llhttp_get_status_code(@parser) != 200
            return: 1
        []char: following := "HTTP/1.1 204 No Content\r\n\r\n"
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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_a7b3dc8ff7a08572"></a>
## `llhttp_get_type`

Некоторые геттеры необходимы для получения данных из parser

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_type ( llhttp_t * parser )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`llhttp_get_type`](../net.lm2#L19153):**

```lm2
net\http\llhttp\llhttp_get_type(input_parser)
```

<a id="worked-capi_a7b3dc8ff7a08572"></a>
**Пример на LMX · `llhttp_get_type`**

Сверим ответ `llhttp_get_type` с контрольным значением `expected` того же типа.

```lm2
uint8_t: observed := net\http\llhttp\llhttp_get_type(parser)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [api.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-85)

Источник: [api.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-83) · [llhttp.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-635) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128) · [api.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-83)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:635 (llhttp: llhttp_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-635) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)


<a id="method-capi_1ba55d8ab6952440"></a>
## `llhttp_get_upgrade`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_upgrade ( llhttp_t * parser )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`llhttp_get_upgrade`](../net.lm2#L19159):**

```lm2
net\http\llhttp\llhttp_get_upgrade(input_parser)
```

**Реализация C:** [api.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-105)

Источник: [llhttp.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-650) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:650 (llhttp: llhttp_get_upgrade)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-650) · [Адаптер LMX: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19128)


<a id="method-capi_81f11b0f8196b67b"></a>
## `llhttp_init`

Инициализируйте parser с определенным type и пользовательскими настройками.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `type` | `llhttp_type_t` | Режим разбора HTTP-запросов, ответов или автоматического распознавания обоих видов сообщений. † |
| `settings` | `const: @llhttp_settings_t` | Таблица обработчиков границ HTTP-сообщения, URL, заголовков, частей тела и завершения. † |

```c
LLHTTP_EXPORT void llhttp_init ( llhttp_t * parser , llhttp_type_t type , const llhttp_settings_t * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_init`](../net.lm2#L19029):**

```lm2
net\http\llhttp\llhttp_init(input_parser input_type input_settings)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: lifetime `settings` должно быть как минимум таким же, как lifetime `parser` здесь. На практике `settings` должна быть либо статической переменной, либо быть выделена с помощью `malloc`, `new`, etc.

</details>

**Реализация C:** [api.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-33)

Источник: [llhttp.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-618) · [Адаптер LMX: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19018) · [llhttp.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-625) · [Адаптер LMX: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19018) · [llhttp.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-618) · [Адаптер LMX: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19018)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:625 (llhttp: llhttp_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-625) · [Адаптер LMX: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19018)


<a id="method-capi_f7713a0b53f9415e"></a>
## `llhttp_message_needs_eof`

Возвращает `1`, если входящее сообщение анализируется до последнего byte и должно быть завершено путем вызова `llhttp_finish()` для EOF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `const: @llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `int`.

```c
LLHTTP_EXPORT int llhttp_message_needs_eof ( const llhttp_t * parser )
```

**Нативный результат:** `int`.

**Форма вызова [`llhttp_message_needs_eof`](../net.lm2#L19061):**

```lm2
net\http\llhttp\llhttp_message_needs_eof(input_parser)
```

**Реализация C:** [http.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=ru#line-129)

Источник: [llhttp.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-692) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053) · [llhttp.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-696) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053) · [llhttp.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-692) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:696 (llhttp: llhttp_message_needs_eof)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-696) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)


<a id="method-capi_ce7f75bb3e5c46ef"></a>
## `llhttp_method_name`

Возвращает текстовое имя method HTTP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `method` | `llhttp_method_t` | Значение перечисления HTTP-методов, текстовое имя которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_method_name ( llhttp_method_t method )
```

**Нативный результат:** `const char *`.

**Форма вызова [`llhttp_method_name`](../net.lm2#L18801):**

```lm2
net\http\llhttp\llhttp_method_name(input_method)
```

<a id="worked-capi_ce7f75bb3e5c46ef"></a>
**Пример на LMX · `llhttp_method_name`**

Сохраним адрес, возвращённый `llhttp_method_name`, и проверим его перед обращением к данным.

```lm2
const: @char: address := net\http\llhttp\llhttp_method_name(method)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [api.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-218)

Источник: [llhttp.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-761) · [Адаптер LMX: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795) · [llhttp.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-763) · [Адаптер LMX: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795) · [llhttp.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-761) · [Адаптер LMX: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:763 (llhttp: llhttp_method_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-763) · [Адаптер LMX: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795)


<a id="method-capi_9244f9399ac426ee"></a>
## `llhttp_pause`

Дальнейшие вызовы `llhttp_execute()` возвращают `HPE_PAUSED` и устанавливают соответствующую причину ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

```c
LLHTTP_EXPORT void llhttp_pause ( llhttp_t * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_pause`](../net.lm2#L19175):**

```lm2
net\http\llhttp\llhttp_pause(input_parser)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Важно: не вызывайте это из callback пользователя! callback пользователя должны возвращать `HPE_PAUSED`, если требуется пауза.

</details>

**Реализация C:** [api.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-160)

Источник: [llhttp.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-704) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-711) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-704) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:711 (llhttp: llhttp_pause)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-711) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)


<a id="method-capi_131c4ec415023bfc"></a>
## `llhttp_reset`

Сбросьте уже инициализированный parser обратно в начальное состояние, сохранив существующий type parser, настройки callback, пользовательские данные и flag щадящего режима.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

```c
LLHTTP_EXPORT void llhttp_reset ( llhttp_t * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_reset`](../net.lm2#L19183):**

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

**Реализация C:** [api.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-110)

Источник: [llhttp.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-652) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-656) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-652) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:656 (llhttp: llhttp_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-656) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)


<a id="method-capi_e73446591ec4684b"></a>
## `llhttp_resume`

Может быть вызван для возобновления выполнения после паузы в callback пользователя. Подробности см. в `llhttp_execute()` выше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

```c
LLHTTP_EXPORT void llhttp_resume ( llhttp_t * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_resume`](../net.lm2#L19191):**

```lm2
net\http\llhttp\llhttp_resume(input_parser)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызовите это только в том случае, если `llhttp_execute()` возвращает `HPE_PAUSED`.

</details>

**Реализация C:** [api.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-170)

Источник: [llhttp.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-713) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-713) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:719 (llhttp: llhttp_resume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)


<a id="method-capi_da432670d3a41cd0"></a>
## `llhttp_resume_after_upgrade`

Может быть вызван для возобновления выполнения после паузы в callback пользователя. Подробности см. в `llhttp_execute()` выше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

```c
LLHTTP_EXPORT void llhttp_resume_after_upgrade ( llhttp_t * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_resume_after_upgrade`](../net.lm2#L19199):**

```lm2
net\http\llhttp\llhttp_resume_after_upgrade(input_parser)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызовите это, только если `llhttp_execute()` возвращает `HPE_PAUSED_UPGRADE`.

</details>

**Реализация C:** [api.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-179)

Источник: [llhttp.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-721) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-727) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163) · [llhttp.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-721) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:727 (llhttp: llhttp_resume_after_upgrade)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-727) · [Адаптер LMX: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19163)


<a id="method-capi_0bae8ba3bb81dc31"></a>
## `llhttp_set_error_reason`

Присвойте словесное описание возвращенной ошибке. Должен вызываться в callback пользователя непосредственно перед возвратом ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `reason` | `const: @char` | Диагностический текст ошибки разборщика или запрошенной пользователем остановки. † |

```c
LLHTTP_EXPORT void llhttp_set_error_reason ( llhttp_t * parser , const char * reason )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_error_reason`](../net.lm2#L18898):**

```lm2
net\http\llhttp\llhttp_set_error_reason(input_parser input_reason)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. error code `HPE_USER` может быть полезен при callback пользователя.

</details>

**Реализация C:** [api.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-198)

Источник: [llhttp.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-741) · [Адаптер LMX: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18889) · [llhttp.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-747) · [Адаптер LMX: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18889) · [llhttp.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-741) · [Адаптер LMX: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18889)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:747 (llhttp: llhttp_set_error_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-747) · [Адаптер LMX: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18889)


<a id="method-capi_cc46b76c10d86535"></a>
## `llhttp_set_lenient_chunked_length`

Включает/отключает мягкую обработку конфликтующих заголовков `Transfer-Encoding` и `Content-Length` (отключено по умолчанию).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «chunked length»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_chunked_length ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_chunked_length`](../net.lm2#L18928):**

```lm2
net\http\llhttp\llhttp_set_lenient_chunked_length(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку, если `Transfer-Encoding` присутствует вместе с `Content-Length`. Эта ошибка важна для предотвращения контрабанды запросов HTTP, но может быть менее желательной для небольшого количества случаев, связанных с устаревшими серверами.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-246)

Источник: [llhttp.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-783) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-795) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-783) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:795 (llhttp: llhttp_set_lenient_chunked_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-795) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_ee52d82ef39b5ba7"></a>
## `llhttp_set_lenient_data_after_close`

Включает/отключает мягкую обработку дополнительных данных, полученных после завершения сообщения и отключения поддержки активности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «data after close»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_data_after_close ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_data_after_close`](../net.lm2#L18936):**

```lm2
net\http\llhttp\llhttp_set_lenient_data_after_close(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку при получении дополнительных неожиданных данных, если сообщение содержит заголовок `Connection` со значением `close`.
С этим flag лишние данные будут удалены без возникновения ошибки.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с отравлением. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-279)

Источник: [llhttp.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-840) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-851) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-840) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:851 (llhttp: llhttp_set_lenient_data_after_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-851) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_2f65aff226b70296"></a>
## `llhttp_set_lenient_header_value_relaxed`

Включает/выключает свободную обработку необычных символов в значениях заголовков.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «header value relaxed»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_header_value_relaxed ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_header_value_relaxed`](../net.lm2#L18945):**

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

**Реализация C:** [api.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-319)

Источник: [llhttp.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-902) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-917) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-902) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:917 (llhttp: llhttp_set_lenient_header_value_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-917) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_a16a82699c0d314d"></a>
## `llhttp_set_lenient_headers`

Включает/отключает щадящий анализ значения заголовка (отключено по умолчанию).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «headers»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_headers ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_headers`](../net.lm2#L18953):**

```lm2
net\http\llhttp\llhttp_set_lenient_headers(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Мягкий синтаксический анализ отключает проверки token значений заголовков, расширяя поддержку протокола llhttp для клиентов/серверов, не соответствующих требованиям. Никакой `HPE_INVALID_HEADER_TOKEN` не будет возникать для неправильных значений заголовка, когда щадящий синтаксический анализ — "on".

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-237)

Источник: [llhttp.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-769) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-780) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-769) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:780 (llhttp: llhttp_set_lenient_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-780) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_20ccef48c479b0ae"></a>
## `llhttp_set_lenient_keep_alive`

Включает/отключает мягкую обработку ответов на запросы `Connection: close` и HTTP/1.0 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «keep alive»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_keep_alive ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_keep_alive`](../net.lm2#L18961):**

```lm2
net\http\llhttp\llhttp_set_lenient_keep_alive(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку (в строгом режиме) или отбрасывает (в свободном режиме) запрос/ответ HTTP после запроса/ответа с `Connection: close` и `Content-Length`. Это важно для предотвращения атак по отравлению cache, но может плохо взаимодействовать с устаревшими и небезопасными клиентами. С этим flag дополнительный запрос/ответ будет анализироваться нормально.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с отравлением. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-255)

Источник: [llhttp.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-798) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-811) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-798) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:811 (llhttp: llhttp_set_lenient_keep_alive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-811) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_e62e46677a3b5632"></a>
## `llhttp_set_lenient_optional_cr_before_lf`

Включает/выключает щадящую обработку разделителей строк.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «optional cr before lf»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_cr_before_lf ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_optional_cr_before_lf`](../net.lm2#L18970):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_cr_before_lf(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку, если LF не предшествует CR при завершении строки запроса, строки состояния, заголовков, заголовка фрагмента или данных фрагмента.
С этим flag для завершения таких разделов требуется только LF.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-303)

Источник: [llhttp.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-865) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-876) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-865) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:876 (llhttp: llhttp_set_lenient_optional_cr_before_lf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-876) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_90ba1eeeada926c5"></a>
## `llhttp_set_lenient_optional_crlf_after_chunk`

Включает/отключает мягкую обработку фрагментов, не разделенных с помощью CRLF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «optional crlf after chunk»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_crlf_after_chunk ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_optional_crlf_after_chunk`](../net.lm2#L18979):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_crlf_after_chunk(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку, когда после данных фрагмента CRLF отсутствует перед запуском нового фрагмента.
С этим flag новый чанк может начаться сразу после предыдущего.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-295)

Источник: [llhttp.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-878) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-888) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-878) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:888 (llhttp: llhttp_set_lenient_optional_crlf_after_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-888) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_511bdfd169943041"></a>
## `llhttp_set_lenient_optional_lf_after_cr`

Включает/отключает мягкую обработку неполных последовательностей CRLF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «optional lf after cr»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_lf_after_cr ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_optional_lf_after_cr`](../net.lm2#L18988):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_lf_after_cr(input_parser input_enabled)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно `llhttp` выдает ошибку, если за CR не следует LF при завершении строки запроса, строки состояния, заголовков или заголовка фрагмента.
С этим flag для завершения таких разделов требуется только CR.

**Включение этого flag может создать проблему безопасности, поскольку вы подвергнетесь атакам с контрабандой запросов. используйте WITH осторожно!**

</details>

**Реализация C:** [api.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-287)

Источник: [llhttp.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-853) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-863) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-853) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:863 (llhttp: llhttp_set_lenient_optional_lf_after_cr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-863) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_f59ed200d23fba79"></a>
## `llhttp_set_lenient_spaces_after_chunk_size`

Включает/отключает мягкую обработку пробелов после размера чанка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «spaces after chunk size»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_spaces_after_chunk_size ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_spaces_after_chunk_size`](../net.lm2#L18997):**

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

**Реализация C:** [api.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-311)

Источник: [llhttp.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-890) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-900) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-890) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:900 (llhttp: llhttp_set_lenient_spaces_after_chunk_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-900) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_fcf723fd88c9d9c8"></a>
## `llhttp_set_lenient_transfer_encoding`

Включает/отключает мягкую обработку заголовка `Transfer-Encoding`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «transfer encoding»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_transfer_encoding ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_transfer_encoding`](../net.lm2#L19005):**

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

**Реализация C:** [api.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-263)

Источник: [llhttp.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-813) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-826) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-813) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:826 (llhttp: llhttp_set_lenient_transfer_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-826) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_7b71ad9fa2ab275f"></a>
## `llhttp_set_lenient_version`

Включает/отключает мягкую обработку версии HTTP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |
| `enabled` | `int` | Включает послабление проверки HTTP «version»; ноль сохраняет строгую проверку. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_version ( llhttp_t * parser , int enabled )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_set_lenient_version`](../net.lm2#L19013):**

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

**Реализация C:** [api.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-271)

Источник: [llhttp.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-838) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919) · [llhttp.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:838 (llhttp: llhttp_set_lenient_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-838) · [Адаптер LMX: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18919)


<a id="method-capi_0d0f1e482e7441f8"></a>
## `llhttp_settings_init`

Инициализируйте object настроек

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@llhttp_settings_t` | Таблица обработчиков границ HTTP-сообщения, URL, заголовков, частей тела и завершения. † |

```c
LLHTTP_EXPORT void llhttp_settings_init ( llhttp_settings_t * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`llhttp_settings_init`](../net.lm2#L19101):**

```lm2
net\http\llhttp\llhttp_settings_init(input_settings)
```

**Реализация C:** [api.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-130)

Источник: [llhttp.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-658) · [Адаптер LMX: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19095) · [llhttp.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-660) · [Адаптер LMX: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19095) · [llhttp.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-658) · [Адаптер LMX: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19095)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:660 (llhttp: llhttp_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-660) · [Адаптер LMX: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19095)


<a id="method-capi_340745d72b699f0f"></a>
## `llhttp_should_keep_alive`

Возвращает `1`, если после последнего успешно проанализированного сообщения могут быть какие-либо другие сообщения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `const: @llhttp_t` | Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков. † |

**Тип результата LMX:** `int`.

```c
LLHTTP_EXPORT int llhttp_should_keep_alive ( const llhttp_t * parser )
```

**Нативный результат:** `int`.

**Форма вызова [`llhttp_should_keep_alive`](../net.lm2#L19068):**

```lm2
net\http\llhttp\llhttp_should_keep_alive(input_parser)
```

**Реализация C:** [http.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=ru#line-156)

Источник: [llhttp.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053) · [llhttp.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053) · [llhttp.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:702 (llhttp: llhttp_should_keep_alive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)


<a id="method-capi_5d02424bac4b456d"></a>
## `llhttp_status_name`

Возвращает текстовое имя статуса HTTP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `llhttp_status_t` | Значение кода состояния HTTP, текстовое имя которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_status_name ( llhttp_status_t status )
```

**Нативный результат:** `const char *`.

**Форма вызова [`llhttp_status_name`](../net.lm2#L18836):**

```lm2
net\http\llhttp\llhttp_status_name(input_status)
```

**Реализация C:** [api.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=ru#line-227)

Источник: [llhttp.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18830) · [llhttp.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-767) · [Адаптер LMX: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18830) · [llhttp.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18830)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Исходник C: llhttp.h:767 (llhttp: llhttp_status_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=ru#line-767) · [Адаптер LMX: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18830)
