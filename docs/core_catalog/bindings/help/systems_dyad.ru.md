# systems:dyad — справка по методам

Закреплённая версия исходников: `915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `dyad_getBytesSent`

Сразу после `dyad_newStream` прочитаем счётчик переданных байтов, ещё до соединения и записи.

```lm2
NewStreamBytes:
    @net\dyad\dyad_Stream: stream
    return: int
    run:
        return: net\dyad\dyad_getBytesSent(stream)
```

Результат равен 0. Это начальное значение удобно сохранить для расчёта объёма последующей передачи.

[`dyad_getBytesSent`](#method-capi_5d416440fd4f8901)

## Практические примеры

- [Снять обработчик до уничтожения потока Dyad](#scenario-more_systems_dyad_listener_lifetime)

## Примеры вызовов

[`dyad_getTime`](#worked-capi_afb91618be6565a4)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_68440d9d1f7e342e"></a>
## `dyad_addListener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `event` | `int` | Вид события DYAD_EVENT_*, регистрация обработчика которого добавляется или удаляется. † |
| `callback` | `dyad_Callback` | Функция-обработчик выбранного события потока. † |
| `udata` | `@` | Данные приложения, сохраняемые вместе с обработчиком и передаваемые в его событии dyad. † |

```c
void dyad_addListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
static void onData(dyad_Event *e) {
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}

```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_addListener`](../net.lm2#L8066):**

```lm2
net\dyad\dyad_addListener(input_stream input_event input_callback input_udata)
```

**Реализация C:** [dyad.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-884)

Источник: [dyad.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055) · [echoserv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-13)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:83 (dyad: dyad_addListener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)


<a id="method-capi_ca09e4186464a2bb"></a>
## `dyad_atPanic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `dyad_PanicCallback` | Обработчик, вызываемый при фатальной ошибке panic в dyad. † |

**Тип результата LMX:** `dyad_PanicCallback`.

```c
dyad_PanicCallback dyad_atPanic ( dyad_PanicCallback func )
```

**Нативный результат:** `dyad_PanicCallback`.

**Форма вызова [`dyad_atPanic`](../net.lm2#L7923):**

```lm2
net\dyad\dyad_atPanic(input_func)
```

**Реализация C:** [dyad.c:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-859)

Источник: [dyad.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:7918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7918)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:76 (dyad: dyad_atPanic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:7918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7918)


<a id="method-capi_8b31b3ea8acb4da9"></a>
## `dyad_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

```c
void dyad_close ( dyad_Stream * stream )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_close`](../net.lm2#L8183):**

```lm2
net\dyad\dyad_close(input_stream)
```

**Реализация C:** [dyad.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-922)

Источник: [dyad.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:89 (dyad: dyad_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)


<a id="method-capi_630ddf05ab68f9ec"></a>
## `dyad_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `host` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `int`.

```c
int dyad_connect ( dyad_Stream * stream , const char * host , int port )
```

**Нативный результат:** `int`.

**Форма вызова [`dyad_connect`](../net.lm2#L7958):**

```lm2
net\dyad\dyad_connect(input_stream input_host input_port)
```

**Реализация C:** [dyad.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1010)

Источник: [dyad.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:82 (dyad: dyad_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7948)


<a id="method-capi_5162133b7573cf20"></a>
## `dyad_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

```c
void dyad_end ( dyad_Stream * stream )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

    } else {
      dyad_writef(e->stream, "bad request '%s'", path);
    }
    /* Close stream when all data has been sent */
    dyad_end(e->stream);
  }
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
}

```

Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

**Форма вызова [`dyad_end`](../net.lm2#L8189):**

```lm2
net\dyad\dyad_end(input_stream)
```

**Реализация C:** [dyad.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-941)

Источник: [dyad.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178) · [httpserv.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:88 (dyad: dyad_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)


<a id="method-capi_9017edee0747072a"></a>
## `dyad_getAddress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `const: @char`.

```c
const char * dyad_getAddress ( dyad_Stream * stream )
```

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c

static void onLine(dyad_Event *e) {
  char path[128];
  if (sscanf(e->data, "GET %127s", path) == 1) {
    /* Print request */
    printf("%s %s\n", dyad_getAddress(e->stream), path);
    /* Send header */
    dyad_writef(e->stream, "HTTP/1.1 200 OK\r\n\r\n");
    /* Handle request */
    if (!strcmp(path, "/")) {
      dyad_writef(e->stream, "<html><body><pre>"
                             "<a href='/date'>date</a><br>"
                             "<a href='/count'>count</a><br>"
```

Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

**Форма вызова [`dyad_getAddress`](../net.lm2#L8136):**

```lm2
net\dyad\dyad_getAddress(input_stream)
```

**Реализация C:** [dyad.c:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1134)

Источник: [dyad.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:8130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8130) · [httpserv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:96 (dyad: dyad_getAddress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:8130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8130)


<a id="method-capi_080bdce2df9904b4"></a>
## `dyad_getBytesReceived`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `int`.

```c
int dyad_getBytesReceived ( dyad_Stream * stream )
```

**Нативный результат:** `int`.

**Форма вызова [`dyad_getBytesReceived`](../net.lm2#L8156):**

```lm2
net\dyad\dyad_getBytesReceived(input_stream)
```

**Реализация C:** [dyad.c:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1149)

Источник: [dyad.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:99 (dyad: dyad_getBytesReceived)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)


<a id="method-capi_5d416440fd4f8901"></a>
## `dyad_getBytesSent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `int`.

```c
int dyad_getBytesSent ( dyad_Stream * stream )
```

**Нативный результат:** `int`.

**Форма вызова [`dyad_getBytesSent`](../net.lm2#L8162):**

```lm2
net\dyad\dyad_getBytesSent(input_stream)
```

**Реализация C:** [dyad.c:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1144)

Источник: [dyad.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:98 (dyad: dyad_getBytesSent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)


<a id="method-capi_f486148b4b283820"></a>
## `dyad_getPort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `int`.

```c
int dyad_getPort ( dyad_Stream * stream )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
}

static void onListen(dyad_Event *e) {
  printf("server listening: http://localhost:%d\n", dyad_getPort(e->stream));
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}


```

Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

**Форма вызова [`dyad_getPort`](../net.lm2#L8168):**

```lm2
net\dyad\dyad_getPort(input_stream)
```

**Реализация C:** [dyad.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1139)

Источник: [dyad.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150) · [httpserv.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:97 (dyad: dyad_getPort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)


<a id="method-capi_bc0802f1d25621ff"></a>
## `dyad_getSocket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `dyad_Socket`.

```c
dyad_Socket dyad_getSocket ( dyad_Stream * stream )
```

**Нативный результат:** `dyad_Socket`.

**Форма вызова [`dyad_getSocket`](../net.lm2#L8146):**

```lm2
net\dyad\dyad_getSocket(input_stream)
```

**Реализация C:** [dyad.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1154)

Источник: [dyad.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:100 (dyad: dyad_getSocket)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8140)


<a id="method-capi_eb501fb38ddf8645"></a>
## `dyad_getState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |

**Тип результата LMX:** `int`.

```c
int dyad_getState ( dyad_Stream * stream )
```

**Нативный результат:** `int`.

**Форма вызова [`dyad_getState`](../net.lm2#L8174):**

```lm2
net\dyad\dyad_getState(input_stream)
```

**Реализация C:** [dyad.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1129)

Источник: [dyad.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:95 (dyad: dyad_getState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)


<a id="method-capi_c4c65c183a0edbeb"></a>
## `dyad_getStreamCount`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int dyad_getStreamCount ( void )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_getStreamCount`](../net.lm2#L8100):**

```lm2
net\dyad\dyad_getStreamCount()
```

**Реализация C:** [dyad.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-844)

Источник: [dyad.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:8095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8095) · [echoserv.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:73 (dyad: dyad_getStreamCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:8095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8095)


<a id="method-capi_afb91618be6565a4"></a>
## `dyad_getTime`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double dyad_getTime ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`dyad_getTime`](../net.lm2#L8092):**

```lm2
net\dyad\dyad_getTime()
```

<a id="worked-capi_afb91618be6565a4"></a>
**Пример на LMX · `dyad_getTime`**

Измерим отклонение результата `dyad_getTime` от опорного значения `reference`.

```lm2
double: observed := net\dyad\dyad_getTime()
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [dyad.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-831)

Источник: [dyad.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8087)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:72 (dyad: dyad_getTime)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8087)


<a id="method-capi_881aefd1e87296ff"></a>
## `dyad_getVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * dyad_getVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`dyad_getVersion`](../net.lm2#L8084):**

```lm2
net\dyad\dyad_getVersion()
```

**Реализация C:** [dyad.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-826)

Источник: [dyad.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8079)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:71 (dyad: dyad_getVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8079)


<a id="method-capi_f3883e3d797134ff"></a>
## `dyad_init`

### Аргументы

Без аргументов.

```c
void dyad_init ( void )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  printf("server error: %s\n", e->msg);
}

int main(void) {
  dyad_Stream *s;
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_init`](../net.lm2#L8115):**

```lm2
net\dyad\dyad_init()
```

**Реализация C:** [dyad.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-798)

Источник: [dyad.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-68) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111) · [echoserv.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-23)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:68 (dyad: dyad_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-68) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

<a id="scenario-more_systems_dyad_listener_lifetime"></a>
**Снять обработчик до уничтожения потока Dyad**

Создадим два ещё не подключённых потока и назначим обработчик уничтожения каждому. У второго потока снимем обработчик до прохода цикла событий.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_dyad.lm2"

MoreSystemsDyadListenerLifetime:
    return: int
    run:
        int: destroyed := 0
        net\dyad\dyad_init()
        net\dyad\dyad_setUpdateTimeout(0)
        @net\dyad\dyad_Stream: first := net\dyad\dyad_newStream()
        @net\dyad\dyad_Stream: second := net\dyad\dyad_newStream()
        Standard\assert(first != 0 && second != 0 && net\dyad\dyad_getStreamCount() = 2)
        net\dyad\dyad_addListener(first DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_addListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_removeListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_update()
        Standard\assert(net\dyad\dyad_getStreamCount() = 0 && destroyed = 1)
        net\dyad\dyad_shutdown()
        Standard\puts("Dyad: 2 streams released, 1 listener called")
        return: 0
```

Цикл удаляет оба закрытых потока, но счётчик вызывается только один раз. Регистрация обработчика и время жизни потока учитываются независимо.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_03653648ed0903e6"></a>
## `dyad_listen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `int`.

```c
int dyad_listen ( dyad_Stream * stream , int port )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_listen`](../net.lm2#L8050):**

```lm2
net\dyad\dyad_listen(input_stream input_port)
```

**Реализация C:** [dyad.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1005)

Источник: [dyad.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8042) · [echoserv.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:79 (dyad: dyad_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8042)


<a id="method-capi_790a2019d66ce168"></a>
## `dyad_listenEx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `host` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `backlog` | `int` | Запрошенная максимальная длина очереди ожидающих соединений слушающего сокета. † |

**Тип результата LMX:** `int`.

```c
int dyad_listenEx ( dyad_Stream * stream , const char * host , int port , int backlog )
```

**Нативный результат:** `int`.

**Форма вызова [`dyad_listenEx`](../net.lm2#L7975):**

```lm2
net\dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
```

**Реализация C:** [dyad.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-951)

Источник: [dyad.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:7963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7963)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:80 (dyad: dyad_listenEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:7963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7963)


<a id="method-capi_82f44c29c13d60b5"></a>
## `dyad_newStream`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@dyad_Stream`.

```c
dyad_Stream * dyad_newStream ( void )
```

**Нативный результат:** `dyad_Stream *`.

**Фрагмент исходного примера:**

```c

int main(void) {
  dyad_Stream *s;
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_newStream`](../net.lm2#L8108):**

```lm2
net\dyad\dyad_newStream()
```

**Реализация C:** [dyad.c:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-870)

Источник: [dyad.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:8103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8103) · [echoserv.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-25)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:78 (dyad: dyad_newStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:8103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8103)


<a id="method-capi_d99ba88aa0fa73fb"></a>
## `dyad_removeAllListeners`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `event` | `int` | Вид события DYAD_EVENT_*, регистрация обработчика которого добавляется или удаляется. † |

```c
void dyad_removeAllListeners ( dyad_Stream * stream , int event )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_removeAllListeners`](../net.lm2#L8027):**

```lm2
net\dyad\dyad_removeAllListeners(input_stream input_event)
```

**Реализация C:** [dyad.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-908)

Источник: [dyad.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:8020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8020)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:87 (dyad: dyad_removeAllListeners)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:8020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8020)


<a id="method-capi_3e7dd30bcd6cc18a"></a>
## `dyad_removeListener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `event` | `int` | Вид события DYAD_EVENT_*, регистрация обработчика которого добавляется или удаляется. † |
| `callback` | `dyad_Callback` | Функция-обработчик выбранного события потока. † |
| `udata` | `@` | Данные приложения, сохраняемые вместе с обработчиком и передаваемые в его событии dyad. † |

```c
void dyad_removeListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_removeListener`](../net.lm2#L8075):**

```lm2
net\dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
```

**Реализация C:** [dyad.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-895)

Источник: [dyad.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:85 (dyad: dyad_removeListener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)


<a id="method-capi_38999bb868130675"></a>
## `dyad_setNoDelay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `opt` | `int` | Признак включения TCP_NODELAY и отключения буферизации Нейгла для этого потока. † |

```c
void dyad_setNoDelay ( dyad_Stream * stream , int opt )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_setNoDelay`](../net.lm2#L8038):**

```lm2
net\dyad\dyad_setNoDelay(input_stream input_opt)
```

**Реализация C:** [dyad.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1123)

Источник: [dyad.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:8031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8031)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:94 (dyad: dyad_setNoDelay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:8031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8031)


<a id="method-capi_fc57773ffeb3deb7"></a>
## `dyad_setTickInterval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seconds` | `double` | Интервал между периодическими событиями tick в секундах. † |

```c
void dyad_setTickInterval ( double seconds )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_setTickInterval`](../net.lm2#L7888):**

```lm2
net\dyad\dyad_setTickInterval(input_seconds)
```

**Реализация C:** [dyad.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-849)

Источник: [dyad.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:74 (dyad: dyad_setTickInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)


<a id="method-capi_982ae3c518460d9d"></a>
## `dyad_setTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `seconds` | `double` | Тайм-аут бездействия потока в секундах. † |

```c
void dyad_setTimeout ( dyad_Stream * stream , double seconds )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_setTimeout`](../net.lm2#L8015):**

```lm2
net\dyad\dyad_setTimeout(input_stream input_seconds)
```

**Реализация C:** [dyad.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1118)

Источник: [dyad.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:8008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8008)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:93 (dyad: dyad_setTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:8008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8008)


<a id="method-capi_5b61c4462fba5bdb"></a>
## `dyad_setUpdateTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seconds` | `double` | Максимальная длительность ожидания в цикле update, в секундах. † |

```c
void dyad_setUpdateTimeout ( double seconds )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_setUpdateTimeout`](../net.lm2#L7893):**

```lm2
net\dyad\dyad_setUpdateTimeout(input_seconds)
```

**Реализация C:** [dyad.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-854)

Источник: [dyad.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:75 (dyad: dyad_setUpdateTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)


<a id="method-capi_ee3b2ae7082936e1"></a>
## `dyad_shutdown`

### Аргументы

Без аргументов.

```c
void dyad_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_shutdown`](../net.lm2#L8120):**

```lm2
net\dyad\dyad_shutdown()
```

**Реализация C:** [dyad.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-812)

Источник: [dyad.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:70 (dyad: dyad_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)


<a id="method-capi_3b09078e8b02fff1"></a>
## `dyad_update`

### Аргументы

Без аргументов.

```c
void dyad_update ( void )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_update`](../net.lm2#L8125):**

```lm2
net\dyad\dyad_update()
```

**Реализация C:** [dyad.c:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-677)

Источник: [dyad.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111) · [echoserv.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-31)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:69 (dyad: dyad_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)


<a id="method-capi_8532646cddeca41c"></a>
## `dyad_vwritef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `fmt` | `const: @char` | Формат в стиле printf для формирования текста, помещаемого в очередь сетевой передачи. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

```c
void dyad_vwritef ( dyad_Stream * stream , const char * fmt , va_list args )
```

**Нативный результат:** `void`.

**Форма вызова [`dyad_vwritef`](../net.lm2#L7989):**

```lm2
net\dyad\dyad_vwritef(input_stream input_fmt input_args)
```

**Реализация C:** [dyad.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1048)

Источник: [dyad.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:7980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7980)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:91 (dyad: dyad_vwritef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:7980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7980)


<a id="method-capi_f98987410de1e9b6"></a>
## `dyad_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `data` | `const: @` | Исходные байты, помещаемые в очередь передачи потока. † |
| `size` | `int` | Число исходных байтов, помещаемых в очередь передачи. † |

```c
void dyad_write ( dyad_Stream * stream , const void * data , int size )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
#include "dyad.h"

/* An echo server: Echos any data received by a client back to the client */

static void onData(dyad_Event *e) {
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Форма вызова [`dyad_write`](../net.lm2#L8003):**

```lm2
net\dyad\dyad_write(input_stream input_data input_size)
```

**Реализация C:** [dyad.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1039)

Источник: [dyad.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:7994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7994) · [echoserv.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-9)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:90 (dyad: dyad_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:7994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7994)


<a id="method-capi_0e33c3e6a20bce52"></a>
## `dyad_writef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@dyad_Stream` | Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий. † |
| `fmt` | `const: @char` | Формат в стиле printf для формирования текста, помещаемого в очередь сетевой передачи. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void dyad_writef ( dyad_Stream * stream , const char * fmt , ... )
```

**Нативный результат:** `void`.

**Форма вызова `dyad_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Фрагмент исходного примера:**

```c
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}

int main(void) {
```

Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

**Реализация C:** [dyad.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1110)

Источник: [dyad.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-92) · [Описание LMX: systems_dyad.lmx:71](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=ru#line-71) · [echoserv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-14)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:92 (dyad: dyad_writef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-92) · [Описание LMX: systems_dyad.lmx:71](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=ru#line-71)
