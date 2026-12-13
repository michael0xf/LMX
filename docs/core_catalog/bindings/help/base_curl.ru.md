# base:curl — справка по методам

Закреплённая версия исходников: `8.23.0`. Лицензия: curl; COPYING сохранён.

<a id="example"></a>
## Пример на LMX · `curl_strequal`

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

[`curl_strequal`](#method-capi_24a6fc47304e058f)

## Практические примеры

- [Изменить путь URL с правильным экранированием](#scenario-more_systems_curl_url_parts)

## Примеры вызовов

[`curl_easy_getinfo_activesocket`](#worked-capi_041bb469d3981de5) · [`curl_easy_getinfo_certinfo`](#worked-capi_71867c21a4060fd2) · [`curl_easy_getinfo_cookielist`](#worked-capi_5bd8bd198bc578b7) · [`curl_easy_getinfo_effective_url`](#worked-capi_7b203014f78d8912)

[`curl_easy_getinfo_response_code`](#worked-capi_cf6f10ba3fefb776) · [`curl_easy_getinfo_size_download_t`](#worked-capi_46f10466f2814998) · [`curl_easy_getinfo_tls_ssl_ptr`](#worked-capi_1c543750085015d0) · [`curl_easy_getinfo_total_time`](#worked-capi_24ad6ec9182dd704)

[`curl_easy_setopt_chunk_bgn_function`](#worked-capi_2586e6260bf390c4) · [`curl_easy_setopt_chunk_end_function`](#worked-capi_62f13ac2eff6708f) · [`curl_easy_setopt_closesocketfunction`](#worked-capi_e42afc6b152f409e) · [`curl_easy_setopt_conv_from_network_function`](#worked-capi_92b588d04ba30ab4)

[`curl_easy_setopt_curlu`](#worked-capi_1faa1ea1b41eda07) · [`curl_easy_setopt_debugfunction`](#worked-capi_dddcfdf81bdd6edd) · [`curl_easy_setopt_errorbuffer`](#worked-capi_2c770dc064774799) · [`curl_easy_setopt_fnmatch_function`](#worked-capi_d1a8d3c433beab28)

[`curl_easy_setopt_hstsreadfunction`](#worked-capi_e183e38a563c16a1) · [`curl_easy_setopt_hstswritefunction`](#worked-capi_42f6fb76f9a66ed1) · [`curl_easy_setopt_httpheader`](#worked-capi_cd8c5be376c57fe5) · [`curl_easy_setopt_httppost`](#worked-capi_ad73eb4bd142e7b3)

[`curl_easy_setopt_infilesize_large`](#worked-capi_cb22c5eb1211a1a3) · [`curl_easy_setopt_interleavefunction`](#worked-capi_b62388d25c4691ec) · [`curl_easy_setopt_ioctlfunction`](#worked-capi_eb3aaa15c7b77d2b) · [`curl_easy_setopt_mimepost`](#worked-capi_7c8e58db67765ab8)

[`curl_easy_setopt_opensocketfunction`](#worked-capi_b9f3ab5aa48bb728) · [`curl_easy_setopt_postfields`](#worked-capi_df65aac35b6dd71d) · [`curl_easy_setopt_prereqfunction`](#worked-capi_851ec29a8dbf6da2) · [`curl_easy_setopt_progressfunction`](#worked-capi_f8c099c40fe319ba)

[`curl_easy_setopt_readfunction`](#worked-capi_a84a3d416eff9faa) · [`curl_easy_setopt_resolver_start_function`](#worked-capi_bb21757badaa54e4) · [`curl_easy_setopt_seekfunction`](#worked-capi_f66d72a3126c2e4c) · [`curl_easy_setopt_share`](#worked-capi_02e8c04c6270368e)

[`curl_easy_setopt_sockoptfunction`](#worked-capi_fff172a9e68896d7) · [`curl_easy_setopt_ssh_hostkeyfunction`](#worked-capi_1655242d77493420) · [`curl_easy_setopt_ssh_keyfunction`](#worked-capi_cba389d5d1d9133d) · [`curl_easy_setopt_ssl_ctx_function`](#worked-capi_20bddeea57719574)

[`curl_easy_setopt_stderr`](#worked-capi_a73dcead24380559) · [`curl_easy_setopt_stream_depends`](#worked-capi_4abbf7a853f41760) · [`curl_easy_setopt_timeout_ms`](#worked-capi_4917216838ac4ff3) · [`curl_easy_setopt_trailerfunction`](#worked-capi_fc270ae18b6eaf82)

[`curl_easy_setopt_url`](#worked-capi_979a7bf098201461) · [`curl_easy_setopt_writedata`](#worked-capi_39d6a2a49c67622e) · [`curl_easy_setopt_writefunction`](#worked-capi_f3bffa7b9a42dd97) · [`curl_easy_setopt_xferinfofunction`](#worked-capi_7dc95a54224e822a)

[`curl_easy_strerror`](#worked-capi_2f7fae68b63fb233) · [`curl_free`](#worked-capi_570104005b07b024) · [`curl_mime_filename`](#worked-capi_702a710aae35a2f4) · [`curl_multi_get_handles`](#worked-capi_8a04cab82b5f6cf5)

[`curl_multi_setopt_content_length_penalty_size`](#worked-capi_190857a67dbf4492) · [`curl_multi_setopt_max_total_connections`](#worked-capi_0df37b342782d84a) · [`curl_multi_setopt_notifyfunction`](#worked-capi_ff9b392e35f0d885) · [`curl_multi_setopt_pipelining_site_bl`](#worked-capi_64fb6b4273df88e3)

[`curl_multi_setopt_pushfunction`](#worked-capi_c0d61211967ca896) · [`curl_multi_setopt_socketdata`](#worked-capi_6d10a95f27f1aaf7) · [`curl_multi_setopt_socketfunction`](#worked-capi_ee648cfb5e74f23a) · [`curl_multi_setopt_timerfunction`](#worked-capi_43d9c9c1dd3b5942)

[`curl_pushheader_bynum`](#worked-capi_51bbd504ea7aa380) · [`curl_share_strerror`](#worked-capi_1696662a194137b0) · [`curl_version_info`](#worked-capi_8de366afb6fc7876) · [`curl_ws_meta`](#worked-capi_c968663621a573d8)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_225046a52fbf3ea1"></a>
## `curl_easy_cleanup`

curl_easy_cleanup() — это внешний интерфейс для очистки/освобождения данного простого handle.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

```c
CURL_EXTERN void curl_easy_cleanup ( CURL * curl )
```

**Нативный результат:** `void`.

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

**Форма вызова [`curl_easy_cleanup`](../net.lm2#L3295):**

```lm2
net\curl\curl_easy_cleanup(input_curl)
```

**Реализация C:** [easy.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-883)

Источник: [easy.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-879) · [easy.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-44) · [Адаптер LMX: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3290) · [http-post.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_beaf9af516f52561"></a>
## `curl_easy_duphandle`

NAME curl_easy_duphandle()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `@CURL`.

```c
CURL_EXTERN CURL * curl_easy_duphandle ( CURL * curl )
```

**Нативный результат:** `CURL *`.

**Форма вызова [`curl_easy_duphandle`](../net.lm2#L3260):**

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

**Реализация C:** [easy.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1002)

Источник: [easy.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-997) · [easy.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:3254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3254) · [easy.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:3254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3254)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d906f296f48c763b"></a>
## `curl_easy_escape`

NAME curl_easy_escape()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `int` | Число входных байтов для процентного кодирования или декодирования; ноль задаёт входную строку с завершающим NUL. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_easy_escape ( CURL * curl , const char * string , int length )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_easy_escape`](../net.lm2#L2760):**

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

**Реализация C:** [escape.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-156)

Источник: [escape.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-153) · [curl.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2719) · [Адаптер LMX: net.lm2:2750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2750) · [curl.h:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2728) · [Адаптер LMX: net.lm2:2750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2750)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_64e04b4d26bae66b"></a>
## `curl_easy_getinfo`

NAME curl_easy_getinfo()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `info` | `CURLINFO` | Переключатель CURLINFO, выбирающий сведения о передаче для получения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_getinfo ( CURL * curl , CURLINFO info , ... )
```

**Нативный результат:** `CURLcode`.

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

**Реализация C:** [easy.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

Источник: [easy.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-46) · [Описание LMX: base_curl.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-193) · [easy.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-59) · [Описание LMX: base_curl.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-193) · [progressfunc.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fprogressfunc.c&lang=ru#line-50)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_041bb469d3981de5"></a>
## `curl_easy_getinfo_activesocket`

Записывает активный сокет соединения или CURL_SOCKET_BAD, если сокета нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `socket` | `@curl_socket_t` | Куда записать дескриптор сокета. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_ACTIVESOCKET, socket);
```

**Форма вызова [`curl_easy_getinfo_activesocket`](../typed/curl.lm2#L425):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_71867c21a4060fd2"></a>
## `curl_easy_getinfo_certinfo`

Записывает указатель на сведения о сертификатах сервера. Сбор этих сведений включают до передачи с помощью CURLOPT_CERTINFO.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `certificates` | `@@struct_curl_certinfo` | Куда записать адрес сведений о цепочке сертификатов. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_CERTINFO, certificates);
```

**Форма вызова [`curl_easy_getinfo_certinfo`](../typed/curl.lm2#L401):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_5bd8bd198bc578b7"></a>
## `curl_easy_getinfo_cookielist`

Возвращает через cookies список известных файлов cookie. Получатель освобождает список вызовом curl_slist_free_all.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `cookies` | `@@struct_curl_slist` | Куда записать адрес списка cookie. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_COOKIELIST, cookies);
```

**Форма вызова [`curl_easy_getinfo_cookielist`](../typed/curl.lm2#L417):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_7b203014f78d8912"></a>
## `curl_easy_getinfo_effective_url`

Записывает указатель на адрес последнего запроса с учётом перенаправлений. Строка принадлежит libcurl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `url` | `@@char` | Куда записать адрес итоговой строки URL. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_EFFECTIVE_URL, url);
```

**Форма вызова [`curl_easy_getinfo_effective_url`](../typed/curl.lm2#L457):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cf6f10ba3fefb776"></a>
## `curl_easy_getinfo_response_code`

Записывает последний код ответа сервера. Если ответа ещё не было, в поле будет 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `status` | `@long` | Куда записать код ответа сервера. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_RESPONSE_CODE, status);
```

**Форма вызова [`curl_easy_getinfo_response_code`](../typed/curl.lm2#L449):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_46f10466f2814998"></a>
## `curl_easy_getinfo_size_download_t`

Записывает размер загруженных данных в байтах без заголовков.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `bytes` | `@curl_off_t` | Куда записать число полученных байтов. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_SIZE_DOWNLOAD_T, bytes);
```

**Форма вызова [`curl_easy_getinfo_size_download_t`](../typed/curl.lm2#L409):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_1c543750085015d0"></a>
## `curl_easy_getinfo_tls_ssl_ptr`

Даёт приложению доступ к сведениям о текущем сеансе TLS. Указатель принадлежит libcurl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `session` | `@@struct_curl_tlssessioninfo` | Куда записать адрес сведений о соединении TLS. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_TLS_SSL_PTR, session);
```

**Форма вызова [`curl_easy_getinfo_tls_ssl_ptr`](../typed/curl.lm2#L433):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_24ad6ec9182dd704"></a>
## `curl_easy_getinfo_total_time`

Записывает общую длительность последней передачи в секундах, включая установление соединения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `seconds` | `@double` | Куда записать длительность передачи в секундах. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_TOTAL_TIME, seconds);
```

**Форма вызова [`curl_easy_getinfo_total_time`](../typed/curl.lm2#L441):**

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

**Реализация C** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d0c2ec1b38c6544e"></a>
## `curl_easy_header`

общедоступный API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `name` | `const: @char` | Имя поля HTTP-заголовка для поиска. † |
| `nameindex` | `size_t` | Номер с нуля данного вхождения имени заголовка среди повторяющихся полей. † |
| `origin` | `uint` | Маска источников заголовков для поиска: обычный ответ, завершающие поля, CONNECT, промежуточный ответ или псевдозаголовок. † |
| `request` | `int` | Индекс запроса в истории передачи, заголовки которого выбираются. † |
| `hout` | `@@struct_curl_header` | Принимает выбранную запись заголовка с именем, значением, числом повторов и источником. † |

**Тип результата LMX:** `CURLHcode`.

```c
CURL_EXTERN CURLHcode curl_easy_header ( CURL * curl , const char * name , size_t nameindex , unsigned int origin , int request , struct curl_header * * hout )
```

**Нативный результат:** `CURLHcode`.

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

**Форма вызова [`curl_easy_header`](../net.lm2#L2800):**

```lm2
net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
```

**Реализация C — варианты исходников:** [headers.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-56) · [headers.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-485)

Источник: [headers.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-55) · [header.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=ru#line-58) · [Адаптер LMX: net.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2782) · [headerapi.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fheaderapi.c&lang=ru#line-65)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_bb3a1e7def17c747"></a>
## `curl_easy_init`

curl_easy_init() — это внешний интерфейс для выделения, настройки и инициализации возвращаемого простого handle. Если что-то пойдет не так, возвращается NULL.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@CURL`.

```c
CURL_EXTERN CURL * curl_easy_init ( void )
```

**Нативный результат:** `CURL *`.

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

**Форма вызова [`curl_easy_init`](../net.lm2#L3195):**

```lm2
net\curl\curl_easy_init()
```

**Реализация C:** [easy.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-368)

Источник: [easy.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-364) · [easy.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-41) · [Адаптер LMX: net.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3188) · [http-post.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-43)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2a234657cd441322"></a>
## `curl_easy_nextheader`

общедоступный API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `origin` | `uint` | Маска источников заголовков для поиска: обычный ответ, завершающие поля, CONNECT, промежуточный ответ или псевдозаголовок. † |
| `request` | `int` | Индекс запроса в истории передачи, заголовки которого выбираются. † |
| `prev` | `@struct_curl_header` | Предыдущая запись заголовка для продолжения перечисления. † |

**Тип результата LMX:** `@struct_curl_header`.

```c
CURL_EXTERN struct curl_header * curl_easy_nextheader ( CURL * curl , unsigned int origin , int request , struct curl_header * prev )
```

**Нативный результат:** `struct curl_header *`.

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

**Форма вызова [`curl_easy_nextheader`](../net.lm2#L2937):**

```lm2
net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
```

**Реализация C — варианты исходников:** [headers.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-218) · [headers.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-501)

Источник: [headers.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-217) · [header.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:2924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2924) · [headerapi.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fheaderapi.c&lang=ru#line-74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d83f346608fa9c1c"></a>
## `curl_easy_option_by_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id` | `CURLoption` | Идентификатор CURLoption, метаданные которого запрашиваются. † |

**Тип результата LMX:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_id ( CURLoption id )
```

**Нативный результат:** `const struct curl_easyoption *`.

**Форма вызова [`curl_easy_option_by_id`](../net.lm2#L2097):**

```lm2
net\curl\curl_easy_option_by_id(input_id)
```

**Реализация C — варианты исходников:** [easygetopt.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-59) · [easygetopt.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-85)

Источник: [options.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2092)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_aaf3d553857445ad"></a>
## `curl_easy_option_by_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Текстовое имя настройки easy для поиска в реестре настроек. † |

**Тип результата LMX:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_name ( const char * name )
```

**Нативный результат:** `const struct curl_easyoption *`.

**Форма вызова [`curl_easy_option_by_name`](../net.lm2#L2159):**

```lm2
net\curl\curl_easy_option_by_name(input_name)
```

**Реализация C — варианты исходников:** [easygetopt.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-53) · [easygetopt.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-79)

Источник: [options.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-59) · [Адаптер LMX: net.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_3631c6d89d8fbb87"></a>
## `curl_easy_option_next`

Перебирает доступные параметры

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prev` | `const: @struct_curl_easyoption` | Предыдущая запись метаданных настройки для продолжения перечисления. † |

**Тип результата LMX:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_next ( const struct curl_easyoption * prev )
```

**Нативный результат:** `const struct curl_easyoption *`.

**Форма вызова [`curl_easy_option_next`](../net.lm2#L3387):**

```lm2
net\curl\curl_easy_option_next(input_prev)
```

**Реализация C — варианты исходников:** [easygetopt.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-65) · [easygetopt.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-91)

Источник: [easygetopt.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-64) · [options.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:3381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3381)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ab559074f9c3151d"></a>
## `curl_easy_pause`

NAME curl_easy_pause()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `action` | `int` | Маска состояния паузы, выбирающая приостановку либо возобновление отправки и приёма. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_pause ( CURL * curl , int action )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_pause`](../net.lm2#L2851):**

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

**Реализация C:** [easy.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1194)

Источник: [easy.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1181) · [curl.h:3273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3273) · [Адаптер LMX: net.lm2:2843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2843) · [curl.h:3282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3282) · [Адаптер LMX: net.lm2:2843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2843)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e6f36bbff10761af"></a>
## `curl_easy_perform`

curl_easy_perform() — это внешний интерфейс, который выполняет блокирующую передачу, как было настроено ранее.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_perform ( CURL * curl )
```

**Нативный результат:** `CURLcode`.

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

**Форма вызова [`curl_easy_perform`](../net.lm2#L3270):**

```lm2
net\curl\curl_easy_perform(input_curl)
```

**Реализация C:** [easy.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-849)

Источник: [easy.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-845) · [easy.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-43) · [Адаптер LMX: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3264) · [http-post.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_92223f22e4fb4985"></a>
## `curl_easy_recv`

NAME curl_easy_recv()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `buffer` | `@` | Целевой байтовый буфер принятых данных соединения. † |
| `buflen` | `size_t` | Вместимость буфера приёма в байтах. † |
| `n` | `@size_t` | Принимает число байтов, фактически прочитанных в буфер. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_recv ( CURL * curl , void * buffer , size_t buflen , size_t * n )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_recv`](../net.lm2#L2868):**

```lm2
net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Получает данные из подключенного socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

</details>

**Реализация C:** [easy.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1300)

Источник: [easy.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:2856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2856) · [easy.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:2856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2856)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_3a658951007c2916"></a>
## `curl_easy_reset`

NAME curl_easy_reset()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

```c
CURL_EXTERN void curl_easy_reset ( CURL * curl )
```

**Нативный результат:** `void`.

**Форма вызова [`curl_easy_reset`](../net.lm2#L3301):**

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

**Реализация C:** [easy.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1142)

Источник: [easy.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1138) · [easy.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3290) · [easy.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-86) · [Адаптер LMX: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b9ff88788ecc8aaf"></a>
## `curl_easy_send`

NAME curl_easy_send()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `buffer` | `const: @` | Исходные байты для отправки по установленному соединению. † |
| `buflen` | `size_t` | Число исходных байтов, предлагаемых в данном вызове отправки. † |
| `n` | `@size_t` | Принимает число исходных байтов, фактически принятых для отправки. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_send ( CURL * curl , const void * buffer , size_t buflen , size_t * n )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_send`](../net.lm2#L2817):**

```lm2
net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Отправляет данные через подключенный socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

Отправляет данные через подключенный socket. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

</details>

**Реализация C:** [easy.c:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1371)

Источник: [easy.c:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1367) · [easy.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:2805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2805) · [easy.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:2805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2805)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_0aa67a0801ca23dc"></a>
## `curl_easy_setopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `option` | `CURLoption` | Типизированный идентификатор настройки дескриптора, задающий договор требуемого значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_setopt ( CURL * curl , CURLoption option , ... )
```

**Нативный результат:** `CURLcode`.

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

**Реализация C:** [setopt.c:2932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

Источник: [easy.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-42) · [Описание LMX: base_curl.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-206) · [http-post.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2586e6260bf390c4"></a>
## `curl_easy_setopt_chunk_bgn_function`

Назначает обработчик начала передачи отдельного файла при выборе файлов по шаблону.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onBegin` | `curl_chunk_bgn_callback` | Обработчик начала передачи файла. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CHUNK_BGN_FUNCTION, onBegin);
```

**Форма вызова [`curl_easy_setopt_chunk_bgn_function`](../typed/curl.lm2#L489):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_62f13ac2eff6708f"></a>
## `curl_easy_setopt_chunk_end_function`

Назначает обработчик завершения передачи отдельного файла при выборе файлов по шаблону.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onEnd` | `curl_chunk_end_callback` | Обработчик завершения передачи файла. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CHUNK_END_FUNCTION, onEnd);
```

**Форма вызова [`curl_easy_setopt_chunk_end_function`](../typed/curl.lm2#L497):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e42afc6b152f409e"></a>
## `curl_easy_setopt_closesocketfunction`

Поручает приложению закрывать сокеты, которые больше не нужны libcurl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `closeSocket` | `curl_closesocket_callback` | Функция закрытия сокета. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CLOSESOCKETFUNCTION, closeSocket);
```

**Форма вызова [`curl_easy_setopt_closesocketfunction`](../typed/curl.lm2#L505):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_92b588d04ba30ab4"></a>
## `curl_easy_setopt_conv_from_network_function`

Передаёт старый обработчик преобразования сетевой кодировки. Эта версия libcurl возвращает CURLE_UNKNOWN_OPTION для данного параметра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `convert` | `curl_conv_callback` | Функция преобразования кодировки. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CONV_FROM_NETWORK_FUNCTION, convert);
```

**Форма вызова [`curl_easy_setopt_conv_from_network_function`](../typed/curl.lm2#L513):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_1faa1ea1b41eda07"></a>
## `curl_easy_setopt_curlu`

Задаёт адрес запроса в виде заранее заполненного объекта CURLU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `address` | `@CURLU` | Объект с разобранным адресом запроса. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CURLU, address);
```

**Форма вызова [`curl_easy_setopt_curlu`](../typed/curl.lm2#L561):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_dddcfdf81bdd6edd"></a>
## `curl_easy_setopt_debugfunction`

Направляет подробные диагностические сообщения обработчику приложения при включённом режиме CURLOPT_VERBOSE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onDebug` | `curl_debug_callback` | Получатель сообщений трассировки. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_DEBUGFUNCTION, onDebug);
```

**Форма вызова [`curl_easy_setopt_debugfunction`](../typed/curl.lm2#L569):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2c770dc064774799"></a>
## `curl_easy_setopt_errorbuffer`

Задаёт буфер для текста ошибки. Выделите не меньше CURL_ERROR_SIZE байт и сохраняйте буфер до отключения или очистки дескриптора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `buffer` | `@char` | Буфер для текста ошибки размером не менее CURL_ERROR_SIZE. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_ERRORBUFFER, buffer);
```

**Форма вызова [`curl_easy_setopt_errorbuffer`](../typed/curl.lm2#L577):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d1a8d3c433beab28"></a>
## `curl_easy_setopt_fnmatch_function`

Задаёт правило сравнения имени файла с шаблоном при выборе файлов для передачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `match` | `curl_fnmatch_callback` | Функция сопоставления имени файла с шаблоном. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_FNMATCH_FUNCTION, match);
```

**Форма вызова [`curl_easy_setopt_fnmatch_function`](../typed/curl.lm2#L585):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e183e38a563c16a1"></a>
## `curl_easy_setopt_hstsreadfunction`

Сообщает libcurl, как читать по одной записи из сохранённых правил обязательного использования HTTPS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `readEntry` | `curl_hstsread_callback` | Чтение записи правил HTTPS. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HSTSREADFUNCTION, readEntry);
```

**Форма вызова [`curl_easy_setopt_hstsreadfunction`](../typed/curl.lm2#L593):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_42f6fb76f9a66ed1"></a>
## `curl_easy_setopt_hstswritefunction`

Назначает обработчик для сохранения правил обязательного использования HTTPS из кеша libcurl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `writeEntry` | `curl_hstswrite_callback` | Сохранение записи правил HTTPS. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HSTSWRITEFUNCTION, writeEntry);
```

**Форма вызова [`curl_easy_setopt_hstswritefunction`](../typed/curl.lm2#L601):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cd8c5be376c57fe5"></a>
## `curl_easy_setopt_httpheader`

Задаёт список HTTP-заголовков запроса. Список должен существовать, пока он используется для передачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `headers` | `@struct_curl_slist` | Список заголовков HTTP. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HTTPHEADER, headers);
```

**Форма вызова [`curl_easy_setopt_httpheader`](../typed/curl.lm2#L553):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ad73eb4bd142e7b3"></a>
## `curl_easy_setopt_httppost`

Задаёт составную HTTP-форму старого формата. Для формы curl_mime служит CURLOPT_MIMEPOST.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `form` | `@struct_curl_httppost` | Данные полей отправляемой формы. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HTTPPOST, form);
```

**Форма вызова [`curl_easy_setopt_httppost`](../typed/curl.lm2#L529):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cb22c5eb1211a1a3"></a>
## `curl_easy_setopt_infilesize_large`

Сообщает размер отправляемого файла в байтах. Тип curl_off_t позволяет задавать размер большого файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `bytes` | `curl_off_t` | Размер в байтах. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_INFILESIZE_LARGE, bytes);
```

**Форма вызова [`curl_easy_setopt_infilesize_large`](../typed/curl.lm2#L545):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b62388d25c4691ec"></a>
## `curl_easy_setopt_interleavefunction`

Передаёт приложению блоки RTP, которые приходят по тому же соединению, что и команды RTSP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `receiveFrame` | `curl_write_callback` | Получатель кадра потока RTSP. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_INTERLEAVEFUNCTION, receiveFrame);
```

**Форма вызова [`curl_easy_setopt_interleavefunction`](../typed/curl.lm2#L609):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_eb3aaa15c7b77d2b"></a>
## `curl_easy_setopt_ioctlfunction`

Назначает обработчик старых команд управления вводом и выводом. Для перемотки источника служит CURLOPT_SEEKFUNCTION.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onControl` | `curl_ioctl_callback` | Обработчик управления вводом и выводом. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_IOCTLFUNCTION, onControl);
```

**Форма вызова [`curl_easy_setopt_ioctlfunction`](../typed/curl.lm2#L617):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_7c8e58db67765ab8"></a>
## `curl_easy_setopt_mimepost`

Задаёт части MIME-сообщения для отправки. Форма должна существовать до конца передачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `form` | `@curl_mime` | Данные полей отправляемой формы. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_MIMEPOST, form);
```

**Форма вызова [`curl_easy_setopt_mimepost`](../typed/curl.lm2#L537):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b9f3ab5aa48bb728"></a>
## `curl_easy_setopt_opensocketfunction`

Поручает приложению создать сокет для соединения с указанным адресом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `openSocket` | `curl_opensocket_callback` | Функция создания сокета. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_OPENSOCKETFUNCTION, openSocket);
```

**Форма вызова [`curl_easy_setopt_opensocketfunction`](../typed/curl.lm2#L633):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_df65aac35b6dd71d"></a>
## `curl_easy_setopt_postfields`

Передаёт тело POST-запроса без копирования. Буфер хранится до конца передачи. Для двоичных данных длина задаётся отдельно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `body` | `@char` | Адрес данных для отправки. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_POSTFIELDS, body);
```

**Форма вызова [`curl_easy_setopt_postfields`](../typed/curl.lm2#L641):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_851ec29a8dbf6da2"></a>
## `curl_easy_setopt_prereqfunction`

Вызывает обработчик после установления соединения, перед отправкой запроса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `beforeRequest` | `curl_prereq_callback` | Действие перед отправкой запроса. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_PREREQFUNCTION, beforeRequest);
```

**Форма вызова [`curl_easy_setopt_prereqfunction`](../typed/curl.lm2#L649):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_f8c099c40fe319ba"></a>
## `curl_easy_setopt_progressfunction`

Подключает прежний обработчик хода передачи с числами double. Для целых счётчиков служит CURLOPT_XFERINFOFUNCTION.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onProgress` | `curl_progress_callback` | Обработчик сведений о ходе передачи. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_PROGRESSFUNCTION, onProgress);
```

**Форма вызова [`curl_easy_setopt_progressfunction`](../typed/curl.lm2#L657):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_a84a3d416eff9faa"></a>
## `curl_easy_setopt_readfunction`

Назначает обработчик, который заполняет буфер данными для отправки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `readBody` | `curl_read_callback` | Функция чтения отправляемых данных. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_READFUNCTION, readBody);
```

**Форма вызова [`curl_easy_setopt_readfunction`](../typed/curl.lm2#L665):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_bb21757badaa54e4"></a>
## `curl_easy_setopt_resolver_start_function`

Назначает обработчик, который вызывается перед разрешением имени узла в сетевой адрес.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `beforeResolve` | `curl_resolver_start_callback` | Действие перед запросом адреса узла. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_RESOLVER_START_FUNCTION, beforeResolve);
```

**Форма вызова [`curl_easy_setopt_resolver_start_function`](../typed/curl.lm2#L673):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_f66d72a3126c2e4c"></a>
## `curl_easy_setopt_seekfunction`

Позволяет libcurl перемещаться по источнику данных при повторной отправке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `seek` | `curl_seek_callback` | Функция перемещения по входным данным. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SEEKFUNCTION, seek);
```

**Форма вызова [`curl_easy_setopt_seekfunction`](../typed/curl.lm2#L681):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_02e8c04c6270368e"></a>
## `curl_easy_setopt_share`

Подключает общие данные к передаче. Один объект CURLSH может обслуживать несколько передач.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `share` | `@CURLSH` | Объект с данными, общими для нескольких передач. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SHARE, share);
```

**Форма вызова [`curl_easy_setopt_share`](../typed/curl.lm2#L465):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_fff172a9e68896d7"></a>
## `curl_easy_setopt_sockoptfunction`

Вызывает обработчик настройки сокета после его создания, до установления соединения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `configureSocket` | `curl_sockopt_callback` | Функция настройки сокета. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SOCKOPTFUNCTION, configureSocket);
```

**Форма вызова [`curl_easy_setopt_sockoptfunction`](../typed/curl.lm2#L689):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_1655242d77493420"></a>
## `curl_easy_setopt_ssh_hostkeyfunction`

Поручает приложению проверить ключ сервера SSH перед продолжением соединения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `checkHostKey` | `curl_sshhostkeycallback` | Проверка ключа сервера SSH. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSH_HOSTKEYFUNCTION, checkHostKey);
```

**Форма вызова [`curl_easy_setopt_ssh_hostkeyfunction`](../typed/curl.lm2#L697):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cba389d5d1d9133d"></a>
## `curl_easy_setopt_ssh_keyfunction`

Назначает обработчик для сопоставления полученного ключа SSH с записью известного сервера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `compareKeys` | `curl_sshkeycallback` | Сопоставление ключей SSH. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSH_KEYFUNCTION, compareKeys);
```

**Форма вызова [`curl_easy_setopt_ssh_keyfunction`](../typed/curl.lm2#L705):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_20bddeea57719574"></a>
## `curl_easy_setopt_ssl_ctx_function`

Позволяет приложению настроить контекст TLS перед согласованием параметров соединения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `configureTls` | `curl_ssl_ctx_callback` | Функция настройки контекста TLS. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSL_CTX_FUNCTION, configureTls);
```

**Форма вызова [`curl_easy_setopt_ssl_ctx_function`](../typed/curl.lm2#L713):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_a73dcead24380559"></a>
## `curl_easy_setopt_stderr`

Направляет диагностические сообщения libcurl в открытый поток.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `stream` | `@FILE` | Поток вывода диагностических сообщений. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_STDERR, stream);
```

**Форма вызова [`curl_easy_setopt_stderr`](../typed/curl.lm2#L473):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_4abbf7a853f41760"></a>
## `curl_easy_setopt_stream_depends`

Передаёт прежнюю зависимость потока от другой передачи. В этой версии libcurl параметр принимается без изменения приоритета.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `parentTransfer` | `@CURL` | Дескриптор родительской передачи. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_STREAM_DEPENDS, parentTransfer);
```

**Форма вызова [`curl_easy_setopt_stream_depends`](../typed/curl.lm2#L521):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_4917216838ac4ff3"></a>
## `curl_easy_setopt_timeout_ms`

Ограничивает общую длительность передачи в миллисекундах. Ноль снимает это ограничение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `milliseconds` | `long` | Предельное время передачи в миллисекундах. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_TIMEOUT_MS, milliseconds);
```

**Форма вызова [`curl_easy_setopt_timeout_ms`](../typed/curl.lm2#L625):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_fc270ae18b6eaf82"></a>
## `curl_easy_setopt_trailerfunction`

Позволяет сформировать дополнительные заголовки, отправляемые после тела запроса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `appendHeaders` | `curl_trailer_callback` | Составление заголовков после тела запроса. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_TRAILERFUNCTION, appendHeaders);
```

**Форма вызова [`curl_easy_setopt_trailerfunction`](../typed/curl.lm2#L729):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_979a7bf098201461"></a>
## `curl_easy_setopt_url`

Задаёт адрес для следующей передачи. libcurl сохраняет копию строки с завершающим нулём.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `url` | `@char` | Адрес запроса, строка с нулём в конце. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_URL, url);
```

**Форма вызова [`curl_easy_setopt_url`](../typed/curl.lm2#L721):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_39d6a2a49c67622e"></a>
## `curl_easy_setopt_writedata`

Передаёт обработчику записи данные приложения. Контекст должен существовать, пока возможен вызов обработчика.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `context` | `@` | Данные приложения для обработчика. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_WRITEDATA, context);
```

**Форма вызова [`curl_easy_setopt_writedata`](../typed/curl.lm2#L481):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_f3bffa7b9a42dd97"></a>
## `curl_easy_setopt_writefunction`

Назначает обработчик, который принимает очередной блок загруженных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `receiveBody` | `curl_write_callback` | Получатель очередной порции данных. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_WRITEFUNCTION, receiveBody);
```

**Форма вызова [`curl_easy_setopt_writefunction`](../typed/curl.lm2#L737):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_7dc95a54224e822a"></a>
## `curl_easy_setopt_xferinfofunction`

Назначает обработчик хода передачи с целыми счётчиками байтов. Для уведомлений отключите CURLOPT_NOPROGRESS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор одной передачи. |
| `onProgress` | `curl_xferinfo_callback` | Обработчик сведений о ходе передачи. |

**Тип результата LMX:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_XFERINFOFUNCTION, onProgress);
```

**Форма вызова [`curl_easy_setopt_xferinfofunction`](../typed/curl.lm2#L745):**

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

**Реализация C** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_fbe67489847645ac"></a>
## `curl_easy_ssls_export`

NAME curl_easy_ssls_export()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `export_fn` | `@curl_ssls_export_cb` | Обработчик получения каждого кэшированного сеанса или билета TLS и его метаданных для экспорта. † |
| `userptr` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_ssls_export ( CURL * curl , curl_ssls_export_cb * export_fn , void * userptr )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_ssls_export`](../net.lm2#L2904):**

```lm2
net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

function curl_easy_ssls_export перебирает все сеансы SSL, хранящиеся в простом handle (или базовом общем ресурсе), и вызывает переданный callback.

</details>

**Реализация C:** [easy.c:1437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1437)

Источник: [curl.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3322) · [Адаптер LMX: net.lm2:2893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2893) · [curl.h:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3332) · [Адаптер LMX: net.lm2:2893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2893)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b214fdcd95bfb5d9"></a>
## `curl_easy_ssls_import`

NAME curl_easy_ssls_import()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `session_key` | `const: @char` | Ключ кэша, определяющий контекст соединения экспортированного сеанса TLS. † |
| `shmac` | `const: @uchar` | Данные аутентификации или HMAC, сопровождающие экспортированный сеанс TLS. † |
| `shmac_len` | `size_t` | Длина или размер данных, на которые ссылается `shmac`. † |
| `sdata` | `const: @uchar` | Сериализованные байты сеанса или билета TLS для импорта в кэш сеансов. † |
| `sdata_len` | `size_t` | Длина или размер данных, на которые ссылается `sdata`. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_ssls_import ( CURL * curl , const char * session_key , const unsigned char * shmac , size_t shmac_len , const unsigned char * sdata , size_t sdata_len )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_ssls_import`](../net.lm2#L2745):**

```lm2
net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

function curl_easy_ssls_import добавляет ранее экспортированный сеанс SSL в cache сеансов SSL простого handle (или базового общего ресурса).

</details>

**Реализация C:** [easy.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1409)

Источник: [curl.h:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3293) · [Адаптер LMX: net.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2729) · [curl.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3301) · [Адаптер LMX: net.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2729)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2f7fae68b63fb233"></a>
## `curl_easy_strerror`

NAME curl_easy_strerror()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CURLcode` | Код ошибки или состояния этой группы API curl, для которого запрашивается читаемое объяснение. † |

**Тип результата LMX:** `const: @char`.

```c
CURL_EXTERN const char * curl_easy_strerror ( CURLcode error )
```

**Нативный результат:** `const char *`.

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

**Форма вызова [`curl_easy_strerror`](../net.lm2#L2077):**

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

**Реализация C:** [strerror.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-34)

Источник: [curl.h:3251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3251) · [Адаптер LMX: net.lm2:2071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2071) · [curl.h:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3260) · [Адаптер LMX: net.lm2:2071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2071) · [http-post.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_31b6df92ceabde26"></a>
## `curl_easy_unescape`

NAME curl_easy_unescape()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `inlength` | `int` | Число входных байтов для процентного кодирования или декодирования; ноль задаёт входную строку с завершающим NUL. † |
| `outlength` | `@int` | Принимает длину декодированных данных в байтах, включая возможные внутренние байты NUL. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_easy_unescape ( CURL * curl , const char * string , int inlength , int * outlength )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_easy_unescape`](../net.lm2#L2777):**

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

**Реализация C:** [escape.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-312)

Источник: [escape.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-305) · [curl.h:2736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2736) · [Адаптер LMX: net.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2765) · [curl.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2747) · [Адаптер LMX: net.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e4c4e2223f807aab"></a>
## `curl_easy_upkeep`

NAME curl_easy_upkeep()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_upkeep ( CURL * curl )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_easy_upkeep`](../net.lm2#L3276):**

```lm2
net\curl\curl_easy_upkeep(input_curl)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Выполняет поддержку соединения для данного handle сеанса.

Выполняет поддержку соединения для данного handle сеанса.

</details>

**Реализация C:** [easy.c:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1396)

Источник: [easy.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1393) · [easy.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3264) · [easy.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_da64c0f3926c796e"></a>
## `curl_escape`

предыдущая версия:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `int` | Число входных байтов для процентного кодирования или декодирования; ноль задаёт входную строку с завершающим NUL. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_escape ( const char * string , int length )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_escape`](../net.lm2#L2403):**

```lm2
net\curl\curl_escape(input_string input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

для ABI-совместимость с предыдущими версиями

</details>

**Реализация C:** [escape.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-36)

Источник: [escape.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-35) · [curl.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2732) · [Адаптер LMX: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2395) · [curl.h:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2733) · [Адаптер LMX: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d7429ac70a754f82"></a>
## `curl_formadd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `httppost` | `@@struct_curl_httppost` | Адрес первой записи старого списка составной формы, обновляемый при добавлении части. † |
| `last_post` | `@@struct_curl_httppost` | Адрес последней записи составной формы, поддерживаемый при добавлении частей. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
CURL_EXTERN CURLFORMcode CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_init()" ) curl_formadd ( struct curl_httppost * * httppost , struct curl_httppost * * last_post , ... )
```

**Нативный результат:** `CURLFORMcode CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_init()" )`.

**Форма вызова `curl_formadd`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C — варианты исходников:** [formdata.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-615) · [formdata.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-850)

Источник: [curl.h:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2662) · [Описание LMX: base_curl.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-216)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ca5c02049f0b8508"></a>
## `curl_formfree`

curl_formfree() — это внешняя function, позволяющая освободить всю цепочку сообщений формы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `form` | `@struct_curl_httppost` | Старый список составной формы с описаниями полей и источниками тела. † |

```c
CURL_EXTERN void CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_free()" ) curl_formfree ( struct curl_httppost * form )
```

**Нативный результат:** `void CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_free()" )`.

**Форма вызова `curl_formfree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C — варианты исходников:** [formdata.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-671) · [formdata.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-867)

Источник: [formdata.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-667) · [curl.h:2698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2698) · [Описание LMX: base_curl.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_5d96da4dee86cf7b"></a>
## `curl_formget`

curl_formget() Сериализуйте структуру curl_httppost. В случае успеха возвращает 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `form` | `@struct_curl_httppost` | Старый список составной формы с описаниями полей и источниками тела. † |
| `arg` | `@` | Контекст приложения для обработчика, принимающего сериализованные байты формы. † |
| `append` | `curl_formget_callback` | Обработчик приёма частей сериализованной составной формы. † |

```c
CURL_EXTERN int CURL_DEPRECATED ( 7.56 . 0 , "" ) curl_formget ( struct curl_httppost * form , void * arg , curl_formget_callback append )
```

**Нативный результат:** `int CURL_DEPRECATED ( 7.56 . 0 , "" )`.

**Форма вызова `curl_formget`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C — варианты исходников:** [formdata.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-633) · [formdata.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-858)

Источник: [formdata.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-626) · [curl.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2688) · [Описание LMX: base_curl.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-218)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_570104005b07b024"></a>
## `curl_free`

NAME curl_free()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Память, выделенная API curl и возвращённая вызывающей стороне для последующего освобождения. † |

```c
CURL_EXTERN void curl_free ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`curl_free`](../net.lm2#L3249):**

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

**Реализация C:** [escape.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-339)

Источник: [escape.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-336) · [curl.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3244) · [curl.h:2764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2764) · [Адаптер LMX: net.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3244)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_025e62202beef778"></a>
## `curl_getdate`

NAME curl_getdate()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Текстовые дата и время для разбора в отметку времени Unix. † |
| `unused` | `const: @time_t` | Неиспользуемый параметр совместимости; в этой реализации он не задаёт текущее время. † |

**Тип результата LMX:** `time_t`.

```c
CURL_EXTERN time_t curl_getdate ( const char * p , const time_t * unused )
```

**Нативный результат:** `time_t`.

**Форма вызова [`curl_getdate`](../net.lm2#L2424):**

```lm2
net\curl\curl_getdate(input_p input_unused)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Возвращает время в секундах с момента 1 января 1970 string времени, указанной в первом argument. argument времени во втором parameter не используется и должен быть установлен на NULL.

</details>

**Реализация C:** [parsedate.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=ru#line-718)

Источник: [curl.h:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2890) · [Адаптер LMX: net.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2415) · [curl.h:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2899) · [Адаптер LMX: net.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2415)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c02ce1a818ab347d"></a>
## `curl_getenv`

NAME curl_getenv()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `variable` | `const: @char` | Имя переменной окружения, значение которой запрашивается. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_getenv ( const char * variable )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_getenv`](../net.lm2#L2181):**

```lm2
net\curl\curl_getenv(input_variable)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Возвращает string с malloc(), которая должна быть обработана с помощью curl_free() после завершения использования. устарел - см. lib/README.curlx

</details>

**Реализация C:** [getenv.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=ru#line-26)

Источник: [curl.h:2700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2700) · [Адаптер LMX: net.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2175) · [curl.h:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2708) · [Адаптер LMX: net.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_393d7668044fb391"></a>
## `curl_global_cleanup`

NAME curl_global_cleanup()

### Аргументы

Без аргументов.

```c
CURL_EXTERN void curl_global_cleanup ( void )
```

**Нативный результат:** `void`.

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

**Форма вызова [`curl_global_cleanup`](../net.lm2#L3239):**

```lm2
net\curl\curl_global_cleanup()
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

curl_global_cleanup() следует вызывать ровно один раз для каждого приложения, использующего libcurl.

curl_global_cleanup() глобально очищает завиток.

</details>

**Реализация C:** [easy.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-289)

Источник: [easy.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-286) · [curl.h:2799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2799) · [Адаптер LMX: net.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3234) · [curl.h:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2807) · [Адаптер LMX: net.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3234) · [http-post.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-61)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_0f3b55fc07f96b64"></a>
## `curl_global_init`

NAME curl_global_init()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `long` | Маска выбираемых средств глобальной инициализации libcurl. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_init ( long flags )
```

**Нативный результат:** `CURLcode`.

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

**Форма вызова [`curl_global_init`](../net.lm2#L2362):**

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

**Реализация C:** [easy.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-233)

Источник: [easy.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-229) · [curl.h:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2766) · [Адаптер LMX: net.lm2:2356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2356) · [curl.h:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2777) · [Адаптер LMX: net.lm2:2356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2356) · [http-post.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=ru#line-38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_963668ef3b257294"></a>
## `curl_global_init_mem`

NAME curl_global_init_mem()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `long` | Маска выбираемых средств глобальной инициализации libcurl. † |
| `m` | `curl_malloc_callback` | Замещающий обработчик malloc для выделения памяти библиотекой. † |
| `f` | `curl_free_callback` | Замещающий обработчик free для освобождения памяти библиотеки. † |
| `r` | `curl_realloc_callback` | Замещающий обработчик realloc для изменения размера выделений библиотеки. † |
| `s` | `curl_strdup_callback` | Замещающий обработчик strdup для копирования строк в выделенную память. † |
| `c` | `curl_calloc_callback` | Замещающий обработчик calloc для выделений с нулевой инициализацией. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_init_mem ( long flags , curl_malloc_callback m , curl_free_callback f , curl_realloc_callback r , curl_strdup_callback s , curl_calloc_callback c )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_global_init_mem`](../net.lm2#L2499):**

```lm2
net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

curl_global_init() или curl_global_init_mem() следует вызывать ровно один раз для каждого приложения, использующего libcurl. Эту function можно использовать для инициализации libcurl и установки пользовательских callback управления memory. Пользователи могут реализовать процедуры управления memory для проверки утечек memory, проверки неправильного использования библиотеки Curl и т. д. Зарегистрированные пользователем процедуры callback вызываются этой библиотекой вместо процедур управления системной memory, таких как malloc, free и т. д.

curl_global_init_mem() глобально инициализирует Curl, а также регистрирует предоставленные пользователем процедуры callback.

</details>

**Реализация C:** [easy.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-249)

Источник: [easy.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-245) · [curl.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2779) · [Адаптер LMX: net.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2483) · [curl.h:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2792) · [Адаптер LMX: net.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_a4f0df4269109bcd"></a>
## `curl_global_sslset`

curl_global_sslset() глобально инициализирует используемый бэкэнд SSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id` | `curl_sslbackend` | Идентификатор запрашиваемой для глобального выбора реализации TLS. † |
| `name` | `const: @char` | Имя запрашиваемой для глобального выбора реализации TLS. † |
| `avail` | `const: @@@curl_ssl_backend` | Принимает список доступных реализаций TLS. † |

**Тип результата LMX:** `CURLsslset`.

```c
CURL_EXTERN CURLsslset curl_global_sslset ( curl_sslbackend id , const char * name , const curl_ssl_backend * * * avail )
```

**Нативный результат:** `CURLsslset`.

**Форма вызова [`curl_global_sslset`](../net.lm2#L2478):**

```lm2
net\curl\curl_global_sslset(input_id input_name input_avail)
```

**Реализация C:** [easy.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-350)

Источник: [easy.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-347) · [curl.h:2867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2867) · [Адаптер LMX: net.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2468)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_9b1e58ae188d4e29"></a>
## `curl_global_trace`

NAME curl_global_trace()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @char` | Текстовая конфигурация выбора компонентов трассировки libcurl. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_trace ( const char * config )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_global_trace`](../net.lm2#L2150):**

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

**Реализация C:** [easy.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-330)

Источник: [easy.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-327) · [curl.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2809) · [Адаптер LMX: net.lm2:2144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2144) · [curl.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2820) · [Адаптер LMX: net.lm2:2144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2144)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c617cd188add3188"></a>
## `curl_maprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_maprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )
```

**Нативный результат:** `char *`.

**Форма вызова `curl_maprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mprintf.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1417)

Источник: [mprintf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-74) · [Описание LMX: base_curl.lmx:234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_edabcf503cdc9b8e"></a>
## `curl_mfprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `@FILE` | Файловый поток C, используемый операцией. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mfprintf ( FILE * fd , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )
```

**Нативный результат:** `int`.

**Форма вызова `curl_mfprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mprintf.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1488)

Источник: [mprintf.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-58) · [Описание LMX: base_curl.lmx:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-235)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_9b1e48e1140819a7"></a>
## `curl_mime_addpart`

NAME curl_mime_addpart()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mime` | `@curl_mime` | Составное тело MIME с частями, заголовками и источниками их данных. † |

**Тип результата LMX:** `@curl_mimepart`.

```c
CURL_EXTERN curl_mimepart * curl_mime_addpart ( curl_mime * mime )
```

**Нативный результат:** `curl_mimepart *`.

**Форма вызова [`curl_mime_addpart`](../net.lm2#L3398):**

```lm2
net\curl\curl_mime_addpart(input_mime)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Добавьте новую пустую часть в заданный context mime и верните handle созданной части.

Создайте часть mime и добавьте ее в список частей handle mime.

</details>

**Реализация C — варианты исходников:** [mime.c:1278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1278) · [mime.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2245)

Источник: [mime.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1277) · [curl.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2482) · [Адаптер LMX: net.lm2:3392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3392) · [curl.h:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2490) · [Адаптер LMX: net.lm2:3392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_6cc3058b3d13ee35"></a>
## `curl_mime_data`

NAME curl_mime_data()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `data` | `const: @char` | Полезные данные в памяти для тела этой части MIME. † |
| `datasize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_data ( curl_mimepart * part , const char * data , size_t datasize )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_data`](../net.lm2#L3093):**

```lm2
net\curl\curl_mime_data(input_part input_data input_datasize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите источник данных части mime из данных memory,

Установите содержимое части mime из данных memory.

</details>

**Реализация C — варианты исходников:** [mime.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1337) · [mime.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2279)

Источник: [mime.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1336) · [curl.h:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2530) · [Адаптер LMX: net.lm2:3082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3082) · [curl.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2537) · [Адаптер LMX: net.lm2:3082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3082)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_91ae41d0baab0760"></a>
## `curl_mime_data_cb`

NAME curl_mime_data_cb()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `datasize` | `curl_off_t` | Известный размер данных в байтах либо специальное значение неизвестного размера для потоковой части. † |
| `readfunc` | `curl_read_callback` | Обработчик предоставления байтов тела этой части MIME. † |
| `seekfunc` | `curl_seek_callback` | Обработчик изменения позиции источника тела MIME при повторе или поиске позиции. † |
| `freefunc` | `curl_free_callback` | Обработчик освобождения прикладного контекста источника данных при очистке части. † |
| `arg` | `@` | Прикладной контекст источника данных для обработчиков чтения, позиции и очистки части. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_data_cb ( curl_mimepart * part , curl_off_t datasize , curl_read_callback readfunc , curl_seek_callback seekfunc , curl_free_callback freefunc , void * arg )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_data_cb`](../net.lm2#L3116):**

```lm2
net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите источник данных части mime из callback.

Установите содержимое части mime из callback.

</details>

**Реализация C — варианты исходников:** [mime.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1479) · [mime.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2294)

Источник: [mime.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1478) · [curl.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2550) · [Адаптер LMX: net.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3098) · [curl.h:2557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2557) · [Адаптер LMX: net.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3098)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_930fa55d6f440a7f"></a>
## `curl_mime_encoder`

NAME curl_mime_encoder()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `encoding` | `const: @char` | Имя кодирования Content-Transfer-Encoding, применяемого к части MIME. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_encoder ( curl_mimepart * part , const char * encoding )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_encoder`](../net.lm2#L3030):**

```lm2
net\curl\curl_mime_encoder(input_part input_encoding)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите кодер передачи mime-данных.

Установите кодер передачи mime-данных.

</details>

**Реализация C — варианты исходников:** [mime.c:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1438) · [mime.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2272)

Источник: [mime.c:1437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1437) · [curl.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2520) · [Адаптер LMX: net.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3021) · [curl.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2527) · [Адаптер LMX: net.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3021)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_09ee675dbb504652"></a>
## `curl_mime_filedata`

NAME curl_mime_filedata()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_filedata ( curl_mimepart * part , const char * filename )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_filedata`](../net.lm2#L3043):**

```lm2
net\curl\curl_mime_filedata(input_part input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите источник данных части mime из именованного файла.

Установите содержимое mime-части из именованного локального файла.

</details>

**Реализация C — варианты исходников:** [mime.c:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1364) · [mime.c:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2287)

Источник: [mime.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1363) · [curl.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2540) · [Адаптер LMX: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3034) · [curl.h:2547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2547) · [Адаптер LMX: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_702a710aae35a2f4"></a>
## `curl_mime_filename`

NAME curl_mime_filename()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `filename` | `const: @char` | Имя файла, сообщаемое для части MIME. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_filename ( curl_mimepart * part , const char * filename )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_filename`](../net.lm2#L3051):**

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

**Реализация C — варианты исходников:** [mime.c:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1320) · [mime.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2258)

Источник: [mime.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1319) · [curl.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2501) · [Адаптер LMX: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3034) · [curl.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2508) · [Адаптер LMX: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b481787d032f339a"></a>
## `curl_mime_free`

NAME curl_mime_free()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mime` | `@curl_mime` | Составное тело MIME с частями, заголовками и источниками их данных. † |

```c
CURL_EXTERN void curl_mime_free ( curl_mime * mime )
```

**Нативный результат:** `void`.

**Форма вызова [`curl_mime_free`](../net.lm2#L3407):**

```lm2
net\curl\curl_mime_free(input_mime)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

освободить handle mime и его подструктуры.

Нерекурсивно удалите handle mime и его части.

</details>

**Реализация C — варианты исходников:** [mime.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1094) · [mime.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2240)

Источник: [mime.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1093) · [curl.h:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2473) · [Адаптер LMX: net.lm2:3402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3402) · [curl.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2480) · [Адаптер LMX: net.lm2:3402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3402)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_830f31febd312f8f"></a>
## `curl_mime_headers`

NAME curl_mime_headers()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `headers` | `@struct_curl_slist` | Связный список строк, используемый libcurl. † |
| `take_ownership` | `int` | Признак передачи части MIME обязанности освободить переданный список заголовков. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_headers ( curl_mimepart * part , struct curl_slist * headers , int take_ownership )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_headers`](../net.lm2#L3146):**

```lm2
net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите заголовки частей mime.

Установите заголовки частей mime.

</details>

**Реализация C — варианты исходников:** [mime.c:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1461) · [mime.c:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2316)

Источник: [mime.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1460) · [curl.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2573) · [Адаптер LMX: net.lm2:3135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3135) · [curl.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2580) · [Адаптер LMX: net.lm2:3135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_3632f1ce8af6a479"></a>
## `curl_mime_init`

NAME curl_mime_init()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `easy` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `@curl_mime`.

```c
CURL_EXTERN curl_mime * curl_mime_init ( CURL * easy )
```

**Нативный результат:** `curl_mime *`.

**Форма вызова [`curl_mime_init`](../net.lm2#L3311):**

```lm2
net\curl\curl_mime_init(input_easy)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Создайте context mime и верните его handle. Простой parameter — это целевой handle.

Mime не скомпилирован: определите заглушки для function, на которые ссылаются извне.

</details>

**Реализация C — варианты исходников:** [mime.c:1246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1246) · [mime.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2234)

Источник: [mime.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2233) · [curl.h:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2463) · [Адаптер LMX: net.lm2:3305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3305) · [curl.h:2471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2471) · [Адаптер LMX: net.lm2:3305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e64a5792f2125256"></a>
## `curl_mime_name`

NAME curl_mime_name()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `name` | `const: @char` | Имя поля формы, объявляемое для этой части MIME. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_name ( curl_mimepart * part , const char * name )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_name`](../net.lm2#L3077):**

```lm2
net\curl\curl_mime_name(input_part input_name)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите имя части mime/form.

Установите имя части mime.

</details>

**Реализация C — варианты исходников:** [mime.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1303) · [mime.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2251)

Источник: [mime.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1302) · [curl.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2492) · [Адаптер LMX: net.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3068) · [curl.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2499) · [Адаптер LMX: net.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3068)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_af47510b16345f1c"></a>
## `curl_mime_subparts`

NAME curl_mime_subparts()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `subparts` | `@curl_mime` | Составное тело MIME с частями, заголовками и источниками их данных. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_subparts ( curl_mimepart * part , curl_mime * subparts )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_subparts`](../net.lm2#L3130):**

```lm2
net\curl\curl_mime_subparts(input_part input_subparts)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите источник данных части mime из подчастей.

</details>

**Реализация C — варианты исходников:** [mime.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1553) · [mime.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2309)

Источник: [curl.h:2564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2564) · [Адаптер LMX: net.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3121) · [curl.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2571) · [Адаптер LMX: net.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_09eb18e37e6575a5"></a>
## `curl_mime_type`

NAME curl_mime_type()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `part` | `@curl_mimepart` | Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки. † |
| `mimetype` | `const: @char` | Медиатип, объявляемый заголовком Content-Type этой части. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_type ( curl_mimepart * part , const char * mimetype )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_mime_type`](../net.lm2#L3064):**

```lm2
net\curl\curl_mime_type(input_part input_mimetype)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Установите type части пантомимы.

Установите type части пантомимы.

</details>

**Реализация C — варианты исходников:** [mime.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1412) · [mime.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2265)

Источник: [mime.c:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1411) · [curl.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2511) · [Адаптер LMX: net.lm2:3055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3055) · [curl.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2518) · [Адаптер LMX: net.lm2:3055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_861cfc914dec0395"></a>
## `curl_mprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )
```

**Нативный результат:** `int`.

**Форма вызова `curl_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mprintf.c:1498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1498)

Источник: [mprintf.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-56) · [Описание LMX: base_curl.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_6e51b34b7b5738b3"></a>
## `curl_msnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Место записи форматированного выходного текста. † |
| `maxlength` | `size_t` | Максимальный размер целевого буфера в байтах, включая завершающий NUL. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_msnprintf ( char * buffer , size_t maxlength , const char * format , ... ) CURL_TEMP_PRINTF ( 3 , 4 )
```

**Нативный результат:** `int`.

**Форма вызова `curl_msnprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mprintf.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1272)

Источник: [mprintf.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-62) · [Описание LMX: base_curl.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_33c81082a283eab3"></a>
## `curl_msprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Место записи форматированного выходного текста. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_msprintf ( char * buffer , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )
```

**Нативный результат:** `int`.

**Форма вызова `curl_msprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mprintf.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1444)

Источник: [mprintf.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-60) · [Описание LMX: base_curl.lmx:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_6221abd410beecac"></a>
## `curl_multi_add_handle`

Имя: curl_multi_add_handle()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_add_handle ( CURLM * m , CURL * curl )
```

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

**Форма вызова [`curl_multi_add_handle`](../net.lm2#L2561):**

```lm2
net\curl\curl_multi_add_handle(input_m input_curl)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: добавление стандартного handle завитка в мультистек

</details>

**Реализация C:** [multi.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-573)

Источник: [multi.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-128) · [Адаптер LMX: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2552) · [multi.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2552) · [multi-single.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cb05bf14aa944f2f"></a>
## `curl_multi_assign`

Имя: curl_multi_assign()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `sockfd` | `curl_socket_t` | Дескриптор сокета для связывания с прикладным состоянием сокета. † |
| `sockp` | `@` | Прикладное состояние сокета, позднее передаваемое обработчику сокетов multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_assign ( CURLM * m , curl_socket_t sockfd , void * sockp )
```

**Результат:** error code CURLM.

**Форма вызова [`curl_multi_assign`](../net.lm2#L2547):**

```lm2
net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Эта function устанавливает связь в мультидескрипторе между данным socket и частным pointer приложения. Это (только) полезно для использования curl_multi_socket.

</details>

**Реализация C:** [multi.c:3835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3835)

Источник: [multi.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-441) · [Адаптер LMX: net.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2536) · [multi.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-450) · [Адаптер LMX: net.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2536)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2b628589caaae459"></a>
## `curl_multi_cleanup`

Имя: curl_multi_cleanup()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_cleanup ( CURLM * m )
```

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

**Форма вызова [`curl_multi_cleanup`](../net.lm2#L3323):**

```lm2
net\curl\curl_multi_cleanup(input_m)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Очищает и удаляет весь мультистек. Он никоим образом не освобождает и не затрагивает отдельные удобные ручки. Нам нужно определить, в каком состоянии будут эти handle, если эта function будет вызвана в середине передачи.

</details>

**Реализация C:** [multi.c:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2984)

Источник: [multi.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-219) · [Адаптер LMX: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3316) · [multi.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3316) · [multi-single.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_6894d80b99b9bf51"></a>
## `curl_multi_fdset`

Имя: curl_multi_fdset()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `read_fd_set` | `@fd_set` | Набор дескрипторов чтения, записи или исключений, дополняемый сокетами передач multi. † |
| `write_fd_set` | `@fd_set` | Набор дескрипторов чтения, записи или исключений, дополняемый сокетами передач multi. † |
| `exc_fd_set` | `@fd_set` | Набор дескрипторов чтения, записи или исключений, дополняемый сокетами передач multi. † |
| `max_fd` | `@int` | Принимает максимальный дескриптор сокета в возвращённых наборах. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_fdset ( CURLM * m , fd_set * read_fd_set , fd_set * write_fd_set , fd_set * exc_fd_set , int * max_fd )
```

**Результат:** type CURLMcode, общий код нескольких ошибок.

**Форма вызова [`curl_multi_fdset`](../net.lm2#L2592):**

```lm2
net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Спросите у Curl наборы fd_set. Приложение может использовать их для включения select() или poll(). Мы хотим, чтобы curl_multi_perform() вызывался, как только один из них будет готов.

</details>

**Реализация C:** [multi.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1240)

Источник: [multi.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:2574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2574) · [multi.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:2574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2574)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_8a04cab82b5f6cf5"></a>
## `curl_multi_get_handles`

Имя: curl_multi_get_handles()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |

**Тип результата LMX:** `@@CURL`.

```c
CURL_EXTERN CURL * * curl_multi_get_handles ( CURLM * m )
```

**Результат:** NULL при ошибке; иначе — pointer типа CURL ** на array.

**Форма вызова [`curl_multi_get_handles`](../net.lm2#L3341):**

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

**Реализация C:** [multi.c:3916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3916)

Источник: [multi.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3334) · [multi.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3334)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_76cacf19caab702f"></a>
## `curl_multi_get_offt`

Имя: curl_multi_get_offt()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `info` | `CURLMinfo_offt` | Выбор числовой информации дескриптора multi для получения. † |
| `pvalue` | `@curl_off_t` | Принимает выбранное числовое значение дескриптора multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_get_offt ( CURLM * m , CURLMinfo_offt info , curl_off_t * pvalue )
```

**Результат:** CULRM_OK или ошибка, когда значение невозможно получить.

**Форма вызова [`curl_multi_get_offt`](../net.lm2#L2515):**

```lm2
net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: извлекает числовое значение для перечислений `CURLMINFO_*`.

</details>

**Реализация C:** [multi.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3946)

Источник: [multi.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:2504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2504) · [multi.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-492) · [Адаптер LMX: net.lm2:2504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2504)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_4f4cb555673f7a53"></a>
## `curl_multi_info_read`

Имя: curl_multi_info_read()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `msgs_in_queue` | `@int` | Принимает число сообщений о завершении, оставшихся в очереди после чтения. † |

**Тип результата LMX:** `@CURLMsg`.

```c
CURL_EXTERN CURLMsg * curl_multi_info_read ( CURLM * m , int * msgs_in_queue )
```

**Результат:** pointer на заполненную структуру или NULL, если она не удалась или структуры закончились. Он также записывает количество сообщений, оставшихся в queue (после этого чтения) в виде integer, на которое указывает второй argument.

**Форма вызова [`curl_multi_info_read`](../net.lm2#L2607):**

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

**Реализация C:** [multi.c:3094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3094)

Источник: [multi.c:3087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3087) · [multi.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-231) · [Адаптер LMX: net.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2597) · [multi.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-259) · [Адаптер LMX: net.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2597)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_75f95689eb694736"></a>
## `curl_multi_init`

Имя: curl_multi_init()

### Аргументы

Без аргументов.

**Тип результата LMX:** `@CURLM`.

```c
CURL_EXTERN CURLM * curl_multi_init ( void )
```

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

**Форма вызова [`curl_multi_init`](../net.lm2#L3205):**

```lm2
net\curl\curl_multi_init()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: инициализация использования многостилевого завитка

</details>

**Реализация C:** [multi.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-377)

Источник: [multi.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:3198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3198) · [multi.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:3198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3198) · [multi-single.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_cbe9e8522921dcf7"></a>
## `curl_multi_notify_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `notification` | `uint` | Категория уведомлений для включения или отключения у дескриптора multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_notify_disable ( CURLM * m , unsigned int notification )
```

**Нативный результат:** `CURLMcode`.

**Форма вызова [`curl_multi_notify_disable`](../net.lm2#L2700):**

```lm2
net\curl\curl_multi_notify_disable(input_m input_notification)
```

**Реализация C:** [multi.c:4226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4226)

Источник: [multi.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-551) · [Адаптер LMX: net.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2693)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c0f53e28574d6bb9"></a>
## `curl_multi_notify_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `notification` | `uint` | Категория уведомлений для включения или отключения у дескриптора multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_notify_enable ( CURLM * m , unsigned int notification )
```

**Нативный результат:** `CURLMcode`.

**Форма вызова [`curl_multi_notify_enable`](../net.lm2#L2706):**

```lm2
net\curl\curl_multi_notify_enable(input_m input_notification)
```

**Реализация C:** [multi.c:4214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4214)

Источник: [multi.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2693)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_eaefb387b512de84"></a>
## `curl_multi_perform`

Имя: curl_multi_perform()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `running_handles` | `@int` | Принимает число дескрипторов easy, передачи которых ещё выполняются. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_perform ( CURLM * m , int * running_handles )
```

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

**Форма вызова [`curl_multi_perform`](../net.lm2#L2621):**

```lm2
net\curl\curl_multi_perform(input_m input_running_handles)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Когда приложение считает, что для Curl есть данные, оно вызывает эту function для чтения/записи всего, что есть в данный момент. Это возвращается, как только чтение и запись завершены. Эта function не требует, чтобы на самом деле были данные, доступные для чтения или чтобы данные могли быть записаны, ее можно вызвать. Он возвращает количество handle, которые все еще передают данные в integer pointer второго argument.

</details>

**Реализация C:** [multi.c:2972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2972)

Источник: [multi.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-200) · [Адаптер LMX: net.lm2:2611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2611) · [multi.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:2611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2611) · [multi-single.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d0627e579b718477"></a>
## `curl_multi_poll`

Имя: curl_multi_poll()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `extra_fds` | `@[]struct_curl_waitfd` | Дополнительные прикладные дескрипторы сокетов с запрошенными и возвращаемыми событиями готовности для ожидания. † |
| `extra_nfds` | `uint` | Число дополнительных записей дескрипторов в extra_fds. † |
| `timeout_ms` | `int` | Время ожидания или длительность в миллисекундах. † |
| `ret` | `@int` | Принимает число дескрипторов, сообщивших события готовности. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_poll ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )
```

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

**Форма вызова [`curl_multi_poll`](../net.lm2#L2676):**

```lm2
net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Опрос всех файловых файлов в наборе CURLM, а также любых дополнительных файловых файлов, переданных function.

</details>

**Реализация C:** [multi.c:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1660)

Источник: [multi.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2660) · [multi.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2660) · [multi-single.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_834406933edd29b2"></a>
## `curl_multi_remove_handle`

Имя: curl_multi_remove_handle()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_remove_handle ( CURLM * m , CURL * curl )
```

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

**Форма вызова [`curl_multi_remove_handle`](../net.lm2#L2569):**

```lm2
net\curl\curl_multi_remove_handle(input_m input_curl)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: снова удаляет handle скручивания из мультистека.

</details>

**Реализация C:** [multi.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-884)

Источник: [multi.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2552) · [multi.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2552) · [multi-single.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=ru#line-76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_e68ae901e3f85f95"></a>
## `curl_multi_setopt`

Имя: curl_multi_setopt()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `option` | `CURLMoption` | Типизированный идентификатор настройки дескриптора, задающий договор требуемого значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_setopt ( CURLM * m , CURLMoption option , ... )
```

**Результат:** error code CURLM.

**Форма вызова `curl_multi_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: устанавливает параметры для мульти-handle.

</details>

**Реализация C:** [multi.c:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

Источник: [multi.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-431) · [Описание LMX: base_curl.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-264) · [multi.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-438) · [Описание LMX: base_curl.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_190857a67dbf4492"></a>
## `curl_multi_setopt_content_length_penalty_size`

Передаёт прежний порог размера ответа для конвейерной обработки HTTP. В этой версии параметр не влияет на планирование.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `bytes` | `curl_off_t` | Размер в байтах. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE, bytes);
```

**Форма вызова [`curl_multi_setopt_content_length_penalty_size`](../typed/curl.lm2#L769):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_0df37b342782d84a"></a>
## `curl_multi_setopt_max_total_connections`

Ограничивает общее число одновременно открытых соединений для группы передач. Ноль снимает ограничение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `limit` | `long` | Максимальное число соединений. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_MAX_TOTAL_CONNECTIONS, limit);
```

**Форма вызова [`curl_multi_setopt_max_total_connections`](../typed/curl.lm2#L777):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ff9b392e35f0d885"></a>
## `curl_multi_setopt_notifyfunction`

Назначает обработчик уведомлений о событиях группы передач. Нужные события выбираются отдельно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `onNotify` | `curl_notify_callback` | Получатель событий группы передач. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_NOTIFYFUNCTION, onNotify);
```

**Форма вызова [`curl_multi_setopt_notifyfunction`](../typed/curl.lm2#L785):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_64fb6b4273df88e3"></a>
## `curl_multi_setopt_pipelining_site_bl`

Передаёт прежний список сайтов с отключённой конвейерной обработкой HTTP. Эта версия libcurl принимает список без изменения поведения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `sites` | `@@char` | Список имён узлов с нулевым указателем в конце. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_PIPELINING_SITE_BL, sites);
```

**Форма вызова [`curl_multi_setopt_pipelining_site_bl`](../typed/curl.lm2#L761):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c0d61211967ca896"></a>
## `curl_multi_setopt_pushfunction`

Позволяет приложению принять или отклонить передачу, предложенную сервером HTTP/2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `onPush` | `curl_push_callback` | Обработчик предложения сервера HTTP/2. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_PUSHFUNCTION, onPush);
```

**Форма вызова [`curl_multi_setopt_pushfunction`](../typed/curl.lm2#L793):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_6d10a95f27f1aaf7"></a>
## `curl_multi_setopt_socketdata`

Передаёт обработчику событий сокетов контекст приложения, общий для группы передач.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `context` | `@` | Данные приложения для обработчика. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_SOCKETDATA, context);
```

**Форма вызова [`curl_multi_setopt_socketdata`](../typed/curl.lm2#L753):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ee648cfb5e74f23a"></a>
## `curl_multi_setopt_socketfunction`

Сообщает циклу событий, когда нужно начать или прекратить наблюдение за сокетом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `onSocket` | `curl_socket_callback` | Обработчик изменения состояния сокета. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_SOCKETFUNCTION, onSocket);
```

**Форма вызова [`curl_multi_setopt_socketfunction`](../typed/curl.lm2#L801):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_43d9c9c1dd3b5942"></a>
## `curl_multi_setopt_timerfunction`

Сообщает циклу событий, на какой срок поставить таймер для очередного вызова libcurl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multi` | `@CURLM` | Дескриптор группы одновременных передач. |
| `onTimer` | `curl_multi_timer_callback` | Функция установки таймера. |

**Тип результата LMX:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_TIMERFUNCTION, onTimer);
```

**Форма вызова [`curl_multi_setopt_timerfunction`](../typed/curl.lm2#L809):**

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

**Реализация C** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_dcd9e803d8780000"></a>
## `curl_multi_socket`

мы определяем curl_multi_socket() в общедоступном заголовке multi.h

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `s` | `curl_socket_t` | Сокет, готовность которого обрабатывается, либо специальное значение тайм-аута curl. † |
| `running_handles` | `@int` | Принимает число дескрипторов easy, передачи которых ещё выполняются. † |

```c
CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket ( CURLM * m , curl_socket_t s , int * running_handles )
```

**Нативный результат:** `CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" )`.

**Форма вызова `curl_multi_socket`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [multi.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3464)

Источник: [multi.c:3461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3461) · [multi.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-317) · [Описание LMX: base_curl.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_522636ed3c383508"></a>
## `curl_multi_socket_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `s` | `curl_socket_t` | Сокет, готовность которого обрабатывается, либо специальное значение тайм-аута curl. † |
| `ev_bitmask` | `int` | Битовая маска наблюдаемых событий готовности или ошибки сокета, передаваемая автомату multi. † |
| `running_handles` | `@int` | Принимает число дескрипторов easy, передачи которых ещё выполняются. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_socket_action ( CURLM * m , curl_socket_t s , int ev_bitmask , int * running_handles )
```

**Нативный результат:** `CURLMcode`.

**Форма вызова [`curl_multi_socket_action`](../net.lm2#L2531):**

```lm2
net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
```

**Реализация C:** [multi.c:3476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3476)

Источник: [multi.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:2520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2f751f4889c267db"></a>
## `curl_multi_socket_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `running_handles` | `@int` | Принимает число дескрипторов easy, передачи которых ещё выполняются. † |

```c
CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket_all ( CURLM * m , int * running_handles )
```

**Нативный результат:** `CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" )`.

**Форма вызова `curl_multi_socket_all`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [multi.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3489)

Источник: [multi.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-325) · [Описание LMX: base_curl.lmx:269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_27f1032fcae3c447"></a>
## `curl_multi_strerror`

Имя: curl_multi_strerror()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CURLMcode` | Код ошибки или состояния этой группы API curl, для которого запрашивается читаемое объяснение. † |

**Тип результата LMX:** `const: @char`.

```c
CURL_EXTERN const char * curl_multi_strerror ( CURLMcode error )
```

**Результат:** pointer на сообщение об ошибке, завершающееся нулем.

**Форма вызова [`curl_multi_strerror`](../net.lm2#L1943):**

```lm2
net\curl\curl_multi_strerror(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: function curl_multi_strerror можно использовать для преобразования значения CURLMcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

</details>

**Реализация C:** [strerror.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-326)

Источник: [multi.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-262) · [Адаптер LMX: net.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1936) · [multi.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1936)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_5ce1f93c1fee37d8"></a>
## `curl_multi_timeout`

Имя: curl_multi_timeout()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `timeout_ms` | `@long` | Принимает рекомендуемый предел ожидания в миллисекундах до следующей обработки тайм-аута multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_timeout ( CURLM * m , long * timeout_ms )
```

**Результат:** error code CURLM.

**Форма вызова [`curl_multi_timeout`](../net.lm2#L2636):**

```lm2
net\curl\curl_multi_timeout(input_m input_timeout_ms)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Возвращает максимальное количество миллисекунд, в течение которых приложению разрешено ждать перед вызовом curl_multi_socket() или curl_multi_perform() (чтобы разрешить выполнение синхронизированных событий libcurl).

</details>

**Реализация C:** [multi.c:3562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3562)

Источник: [multi.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:2626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2626) · [multi.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-343) · [Адаптер LMX: net.lm2:2626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2626)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_ba9e42482d3e61cd"></a>
## `curl_multi_wait`

Имя: curl_multi_wait()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `extra_fds` | `@[]struct_curl_waitfd` | Дополнительные прикладные дескрипторы сокетов с запрошенными и возвращаемыми событиями готовности для ожидания. † |
| `extra_nfds` | `uint` | Число дополнительных записей дескрипторов в extra_fds. † |
| `timeout_ms` | `int` | Время ожидания или длительность в миллисекундах. † |
| `ret` | `@int` | Принимает число дескрипторов, сообщивших события готовности. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_wait ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )
```

**Результат:** type CURLMcode, общий код нескольких ошибок.

**Форма вызова [`curl_multi_wait`](../net.lm2#L2688):**

```lm2
net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: Опрос всех файловых файлов в наборе CURLM, а также любых дополнительных файловых файлов, переданных function.

</details>

**Реализация C:** [multi.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1644)

Источник: [multi.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2660) · [multi.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-171) · [Адаптер LMX: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2660)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b5834e5ab3ef66e6"></a>
## `curl_multi_waitfds`

Имя: curl_multi_waitfds()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |
| `ufds` | `@struct_curl_waitfd` | Целевой массив дескрипторов сокетов и интересующих событий готовности дескриптора multi. † |
| `size` | `uint` | Вместимость переданного массива curl_waitfd в элементах. † |
| `fd_count` | `@uint` | Принимает число записей сокетов, требуемых дескриптору multi. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_waitfds ( CURLM * m , struct curl_waitfd * ufds , unsigned int size , unsigned int * fd_count )
```

**Результат:** type CURLMcode, общий код нескольких ошибок.

**Форма вызова [`curl_multi_waitfds`](../net.lm2#L2655):**

```lm2
net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: запросите у Curl fds для опроса. Приложение может использовать их для опроса.
Мы хотим, чтобы curl_multi_perform() вызывался, как только один из них будет готов. Передача нулевого размера позволяет получить количество файловых файлов.

</details>

**Реализация C:** [multi.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1295)

Источник: [multi.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2641) · [multi.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_469c91b150b07d33"></a>
## `curl_multi_wakeup`

Имя: curl_multi_wakeup()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@CURLM` | Дескриптор libcurl multi для координации нескольких передач. † |

**Тип результата LMX:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_wakeup ( CURLM * m )
```

**Результат:** type CURLMcode, общий код нескольких ошибок.

**Форма вызова [`curl_multi_wakeup`](../net.lm2#L3330):**

```lm2
net\curl\curl_multi_wakeup(input_m)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Описание: пробуждает спящий звонок curl_multi_poll.

</details>

**Реализация C:** [multi.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1676)

Источник: [multi.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-191) · [Адаптер LMX: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3316) · [multi.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-198) · [Адаптер LMX: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b6cb9c4558a62f17"></a>
## `curl_mvaprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_mvaprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_mvaprintf`](../net.lm2#L2447):**

```lm2
net\curl\curl_mvaprintf(input_format input_args)
```

**Реализация C:** [mprintf.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1395)

Источник: [mprintf.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:2440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_2c55277186ea4d38"></a>
## `curl_mvfprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `@FILE` | Файловый поток C, используемый операцией. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mvfprintf ( FILE * fd , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_mvfprintf`](../net.lm2#L2951):**

```lm2
net\curl\curl_mvfprintf(input_fd input_format input_args)
```

**Реализация C:** [mprintf.c:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1476)

Источник: [mprintf.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2942)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b47b652328fdee2b"></a>
## `curl_mvprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mvprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_mvprintf`](../net.lm2#L2436):**

```lm2
net\curl\curl_mvprintf(input_format input_args)
```

**Реализация C:** [mprintf.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1515)

Источник: [mprintf.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d2cc9e88a0d69e8e"></a>
## `curl_mvsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Место записи форматированного выходного текста. † |
| `maxlength` | `size_t` | Максимальный размер целевого буфера в байтах, включая завершающий NUL. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mvsnprintf ( char * buffer , size_t maxlength , const char * format , va_list args ) CURL_TEMP_PRINTF ( 3 , 0 )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_mvsnprintf`](../net.lm2#L2997):**

```lm2
net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
```

**Реализация C:** [mprintf.c:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1247)

Источник: [mprintf.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:2986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_57feed99c313c3b5"></a>
## `curl_mvsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | Место записи форматированного выходного текста. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_mvsprintf ( char * buffer , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_mvsprintf`](../net.lm2#L2981):**

```lm2
net\curl\curl_mvsprintf(input_buffer input_format input_args)
```

**Реализация C:** [mprintf.c:1508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1508)

Источник: [mprintf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:2972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2972)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_3f88402d7ade763e"></a>
## `curl_pushheader_byname`

function доступа к заголовку push. Используется только из callback push

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `@struct_curl_pushheaders` | Коллекция заголовков серверной отправки HTTP/2, предоставленная обработчику push. † |
| `name` | `const: @char` | Имя поля заголовка для получения из запроса push. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_pushheader_byname ( struct curl_pushheaders * h , const char * name )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_pushheader_byname`](../net.lm2#L3159):**

```lm2
net\curl\curl_pushheader_byname(input_h input_name)
```

**Реализация C — варианты исходников:** [http2.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-696) · [http2.c:3009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3009)

Источник: [http2.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-693) · [multi.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:3151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_51bbd504ea7aa380"></a>
## `curl_pushheader_bynum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `@struct_curl_pushheaders` | Коллекция заголовков серверной отправки HTTP/2, предоставленная обработчику push. † |
| `num` | `size_t` | Индекс с нуля получаемого заголовка запроса push. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_pushheader_bynum ( struct curl_pushheaders * h , size_t num )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_pushheader_bynum`](../net.lm2#L3171):**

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

**Реализация C — варианты исходников:** [http2.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-680) · [http2.c:3002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3002)

Источник: [multi.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:3164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_688125b227f6fc79"></a>
## `curl_share_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sh` | `@CURLSH` | Общий дескриптор, задающий совместное использование кэшей и состояния дескрипторами easy и обработчики блокировки. † |

**Тип результата LMX:** `CURLSHcode`.

```c
CURL_EXTERN CURLSHcode curl_share_cleanup ( CURLSH * sh )
```

**Нативный результат:** `CURLSHcode`.

**Форма вызова [`curl_share_cleanup`](../net.lm2#L3352):**

```lm2
net\curl\curl_share_cleanup(input_sh)
```

**Реализация C:** [curl_share.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-359)

Источник: [curl.h:3111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3111) · [Адаптер LMX: net.lm2:3346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d160282d49209f43"></a>
## `curl_share_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@CURLSH`.

```c
CURL_EXTERN CURLSH * curl_share_init ( void )
```

**Нативный результат:** `CURLSH *`.

**Форма вызова [`curl_share_init`](../net.lm2#L3213):**

```lm2
net\curl\curl_share_init()
```

**Реализация C:** [curl_share.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-71)

Источник: [curl.h:3109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3109) · [Адаптер LMX: net.lm2:3208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_81698f100422a8a8"></a>
## `curl_share_setopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sh` | `@CURLSH` | Общий дескриптор, задающий совместное использование кэшей и состояния дескрипторами easy и обработчики блокировки. † |
| `option` | `CURLSHoption` | Типизированный идентификатор настройки дескриптора, задающий договор требуемого значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `CURLSHcode`.

```c
CURL_EXTERN CURLSHcode curl_share_setopt ( CURLSH * sh , CURLSHoption option , ... )
```

**Нативный результат:** `CURLSHcode`.

**Форма вызова `curl_share_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [curl_share.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-194)

Источник: [curl.h:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3110) · [Описание LMX: base_curl.lmx:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=ru#line-294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_1696662a194137b0"></a>
## `curl_share_strerror`

NAME curl_share_strerror()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CURLSHcode` | Код ошибки или состояния этой группы API curl, для которого запрашивается читаемое объяснение. † |

**Тип результата LMX:** `const: @char`.

```c
CURL_EXTERN const char * curl_share_strerror ( CURLSHcode error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`curl_share_strerror`](../net.lm2#L2004):**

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

**Реализация C:** [strerror.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-385)

Источник: [curl.h:3262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3262) · [Адаптер LMX: net.lm2:1998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1998) · [curl.h:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3271) · [Адаптер LMX: net.lm2:1998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1998)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_77ed6ee7f7815598"></a>
## `curl_slist_append`

NAME curl_slist_append()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_curl_slist` | Связный список строк, используемый libcurl. † |
| `data` | `const: @char` | Текст с завершающим NUL для копирования в новую запись списка строк. † |

**Тип результата LMX:** `@struct_curl_slist`.

```c
CURL_EXTERN struct curl_slist * curl_slist_append ( struct curl_slist * list , const char * data )
```

**Нативный результат:** `struct curl_slist *`.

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

**Форма вызова [`curl_slist_append`](../net.lm2#L3184):**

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

**Реализация C:** [slist.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-85)

Источник: [slist.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-78) · [curl.h:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2870) · [Адаптер LMX: net.lm2:3176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3176) · [curl.h:2878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2878) · [Адаптер LMX: net.lm2:3176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3176) · [httpcustomheader.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttpcustomheader.c&lang=ru#line-45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_92dbb5fb8e17cde2"></a>
## `curl_slist_free_all`

NAME curl_slist_free_all()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@struct_curl_slist` | Связный список строк, используемый libcurl. † |

```c
CURL_EXTERN void curl_slist_free_all ( struct curl_slist * list )
```

**Нативный результат:** `void`.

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

**Форма вызова [`curl_slist_free_all`](../net.lm2#L3417):**

```lm2
net\curl\curl_slist_free_all(input_list)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

освободите ранее созданный curl_slist.

будь милым и очисти ресурсы

</details>

**Реализация C:** [slist.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-124)

Источник: [slist.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-123) · [curl.h:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2881) · [Адаптер LMX: net.lm2:3412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3412) · [curl.h:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2888) · [Адаптер LMX: net.lm2:3412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3412) · [httpcustomheader.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttpcustomheader.c&lang=ru#line-73)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_24a6fc47304e058f"></a>
## `curl_strequal`

curl_strequal() и curl_strnequal() подлежат удалению в будущем выпуске.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `s2` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_strequal ( const char * s1 , const char * s2 )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_strequal`](../net.lm2#L2171):**

```lm2
net\curl\curl_strequal(input_s1 input_s2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

--- общественная function ---

</details>

**Реализация C:** [strequal.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-76)

Источник: [strequal.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-75) · [curl.h:2451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2451) · [Адаптер LMX: net.lm2:2163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2163) · [curl.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2453) · [Адаптер LMX: net.lm2:2163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2163)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_fbbdc53a0aa06eeb"></a>
## `curl_strnequal`

--- общественная function ---

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `s2` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `n` | `size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
CURL_EXTERN int curl_strnequal ( const char * s1 , const char * s2 , size_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`curl_strnequal`](../net.lm2#L2390):**

```lm2
net\curl\curl_strnequal(input_s1 input_s2 input_n)
```

**Реализация C:** [strequal.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-87)

Источник: [strequal.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-86) · [curl.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2454) · [Адаптер LMX: net.lm2:2380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2380)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_9c8f34182d0750e1"></a>
## `curl_unescape`

предыдущая версия

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `int` | Число входных байтов для процентного кодирования или декодирования; ноль задаёт входную строку с завершающим NUL. † |

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_unescape ( const char * string , int length )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_unescape`](../net.lm2#L2410):**

```lm2
net\curl\curl_unescape(input_string input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

для ABI-совместимость с предыдущими версиями

</details>

**Реализация C:** [escape.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-42)

Источник: [escape.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-41) · [curl.h:2752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2752) · [Адаптер LMX: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2395) · [curl.h:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2753) · [Адаптер LMX: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c6d8a63c6aafabe5"></a>
## `curl_url`

curl_url() создает новый handle CURLU и возвращает pointer на него. Должен быть освобожден с помощью curl_url_cleanup().

### Аргументы

Без аргументов.

**Тип результата LMX:** `@CURLU`.

```c
CURL_EXTERN CURLU * curl_url ( void )
```

**Нативный результат:** `CURLU *`.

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

**Форма вызова [`curl_url`](../net.lm2#L3222):**

```lm2
net\curl\curl_url()
```

**Реализация C:** [urlapi.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1412)

Источник: [urlapi.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3216) · [urlapi.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3216) · [urlapi.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=ru#line-46)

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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_4c6a748e9b425ef1"></a>
## `curl_url_cleanup`

curl_url_cleanup() освобождает handle CURLU и связанные с ним ресурсы, используемые для анализа URL. Он не освобождает string, ранее возвращенные с помощью URL API..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u` | `@CURLU` | Объект разобранного URL с отдельно хранимыми компонентами схемы, узла, пути, запроса и фрагмента. † |

```c
CURL_EXTERN void curl_url_cleanup ( CURLU * u )
```

**Нативный результат:** `void`.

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

**Форма вызова [`curl_url_cleanup`](../net.lm2#L3363):**

```lm2
net\curl\curl_url_cleanup(input_u)
```

**Реализация C:** [urlapi.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1417)

Источник: [urlapi.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:3357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3357) · [urlapi.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:3357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3357) · [urlapi.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=ru#line-73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_d77164632747734a"></a>
## `curl_url_dup`

curl_url_dup() дублирует handle CURLU и возвращает новую копию. Новый handle также необходимо освободить с помощью curl_url_cleanup().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `const: @CURLU` | Объект разобранного URL с отдельно хранимыми компонентами схемы, узла, пути, запроса и фрагмента. † |

**Тип результата LMX:** `@CURLU`.

```c
CURL_EXTERN CURLU * curl_url_dup ( const CURLU * in )
```

**Нативный результат:** `CURLU *`.

**Форма вызова [`curl_url_dup`](../net.lm2#L3376):**

```lm2
net\curl\curl_url_dup(input_in)
```

**Реализация C:** [urlapi.c:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1434)

Источник: [urlapi.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3368) · [urlapi.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_9361f87c1683fde4"></a>
## `curl_url_get`

curl_url_get() извлекает определенную часть URL из handle CURLU. Возвращает error code. Возвращенный pointer впоследствии необходимо освободить с помощью curl_free().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u` | `const: @CURLU` | Объект разобранного URL с отдельно хранимыми компонентами схемы, узла, пути, запроса и фрагмента. † |
| `what` | `CURLUPart` | Выбор компонента URL, например всего URL, схемы, узла, пути либо запроса. † |
| `part` | `@@char` | Принимает выбранный компонент URL как выделенную строку. † |
| `flags` | `uint` | Флаги API URL, управляющие разбором, кодированием и оформлением компонента в этой операции. † |

**Тип результата LMX:** `CURLUcode`.

```c
CURL_EXTERN CURLUcode curl_url_get ( const CURLU * u , CURLUPart what , char * * part , unsigned int flags )
```

**Нативный результат:** `CURLUcode`.

**Форма вызова [`curl_url_get`](../net.lm2#L3016):**

```lm2
net\curl\curl_url_get(input_u input_what input_part input_flags)
```

**Реализация C:** [urlapi.c:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1682)

Источник: [urlapi.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3002) · [urlapi.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3002)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_f5e5d0ca05df4fe6"></a>
## `curl_url_set`

curl_url_set() устанавливает определенную часть URL в handle CURLU. Возвращает error code. Переданная string копируется. Передача NULL вместо string части очищает эту часть.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u` | `@CURLU` | Объект разобранного URL с отдельно хранимыми компонентами схемы, узла, пути, запроса и фрагмента. † |
| `what` | `CURLUPart` | Выбор компонента URL, например всего URL, схемы, узла, пути либо запроса. † |
| `part` | `const: @char` | Новое текстовое значение выбранного компонента URL. † |
| `flags` | `uint` | Флаги API URL, управляющие разбором, кодированием и оформлением компонента в этой операции. † |

**Тип результата LMX:** `CURLUcode`.

```c
CURL_EXTERN CURLUcode curl_url_set ( CURLU * u , CURLUPart what , const char * part , unsigned int flags )
```

**Нативный результат:** `CURLUcode`.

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

**Форма вызова [`curl_url_set`](../net.lm2#L2724):**

```lm2
net\curl\curl_url_set(input_u input_what input_part input_flags)
```

**Реализация C:** [urlapi.c:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-2090)

Источник: [urlapi.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:2711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2711) · [urlapi.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-142) · [Адаптер LMX: net.lm2:2711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2711) · [urlapi.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=ru#line-47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_f8fddac1b197a527"></a>
## `curl_url_strerror`

curl_url_strerror() превращает значение CURLUcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CURLUcode` | Код ошибки или состояния этой группы API curl, для которого запрашивается читаемое объяснение. † |

**Тип результата LMX:** `const: @char`.

```c
CURL_EXTERN const char * curl_url_strerror ( CURLUcode error )
```

**Нативный результат:** `const char *`.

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

**Форма вызова [`curl_url_strerror`](../net.lm2#L2056):**

```lm2
net\curl\curl_url_strerror(input_error)
```

**Реализация C:** [strerror.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-420)

Источник: [urlapi.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:2049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2049) · [urlapi.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:2049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2049) · [urlapi.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=ru#line-51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_73b66e32017748d9"></a>
## `curl_version`

NAME curl_version()

### Аргументы

Без аргументов.

**Тип результата LMX:** `@char`.

```c
CURL_EXTERN char * curl_version ( void )
```

**Нативный результат:** `char *`.

**Форма вызова [`curl_version`](../net.lm2#L3231):**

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

**Реализация C:** [version.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-140)

Источник: [version.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-130) · [curl.h:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2710) · [Адаптер LMX: net.lm2:3225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3225) · [curl.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-2717) · [Адаптер LMX: net.lm2:3225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_8de366afb6fc7876"></a>
## `curl_version_info`

NAME curl_version_info()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stamp` | `CURLversion` | Поколение структуры сведений о версии, известное вызывающей стороне. † |

**Тип результата LMX:** `@curl_version_info_data`.

```c
CURL_EXTERN curl_version_info_data * curl_version_info ( CURLversion stamp )
```

**Нативный результат:** `curl_version_info_data *`.

**Форма вызова [`curl_version_info`](../net.lm2#L2128):**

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

**Реализация C:** [version.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-574)

Источник: [curl.h:3241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3241) · [Адаптер LMX: net.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2122) · [curl.h:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=ru#line-3249) · [Адаптер LMX: net.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_c968663621a573d8"></a>
## `curl_ws_meta`

bit для bitmask CURLOPT_WS_OPTIONS:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |

**Тип результата LMX:** `const: @struct_curl_ws_frame`.

```c
CURL_EXTERN const struct curl_ws_frame * curl_ws_meta ( CURL * curl )
```

**Нативный результат:** `const struct curl_ws_frame *`.

**Форма вызова [`curl_ws_meta`](../net.lm2#L3286):**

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

**Реализация C — варианты исходников:** [ws.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1948) · [ws.c:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2060)

Источник: [websockets.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3280) · [websockets.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_7269e28ba48a2bf5"></a>
## `curl_ws_recv`

NAME curl_ws_recv()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `buffer` | `@` | Целевой байтовый буфер принятых данных соединения. † |
| `buflen` | `size_t` | Вместимость буфера приёма в байтах. † |
| `recv` | `@size_t` | Принимает число байтов, фактически прочитанных в буфер. † |
| `metap` | `const: @@struct_curl_ws_frame` | Принимает метаданные кадра WebSocket: флаги типа, смещение данных, остаток байтов и длину текущего фрагмента. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_recv ( CURL * curl , void * buffer , size_t buflen , size_t * recv , const struct curl_ws_frame * * metap )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_ws_recv`](../net.lm2#L2888):**

```lm2
net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Получает данные от соединения через веб-сокет. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

</details>

**Реализация C — варианты исходников:** [ws.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1596) · [ws.c:2034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2034)

Источник: [websockets.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-47) · [Адаптер LMX: net.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2873) · [websockets.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-55) · [Адаптер LMX: net.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2873)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_bf206ba5de51853b"></a>
## `curl_ws_send`

NAME curl_ws_send()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `buffer_arg` | `const: @` | Исходные байты для отправки по установленному соединению. † |
| `buflen` | `size_t` | Число исходных байтов, предлагаемых в данном вызове отправки. † |
| `sent` | `@size_t` | Принимает число исходных байтов, фактически принятых для отправки. † |
| `fragsize` | `curl_off_t` | Полный размер полезных данных кадра, передаваемого частями с CURLWS_OFFSET. † |
| `flags` | `uint` | Флаги кадра WebSocket, выбирающие текст, двоичные данные, продолжение либо управляющее поведение. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_send ( CURL * curl , const void * buffer_arg , size_t buflen , size_t * sent , curl_off_t fragsize , unsigned int flags )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_ws_send`](../net.lm2#L2838):**

```lm2
net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Отправляет данные через соединение через веб-сокет. Используйте после успешного выполнения curl_easy_perform() с опцией CURLOPT_CONNECT_ONLY.

</details>

**Реализация C — варианты исходников:** [ws.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1855) · [ws.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2046)

Источник: [websockets.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:2822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2822) · [websockets.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:2822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2822)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_9583a41df0c18242"></a>
## `curl_ws_start_frame`

NAME curl_ws_start_frame()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curl` | `@CURL` | Дескриптор libcurl easy с настройками отдельной передачи данных. † |
| `flags` | `uint` | Флаги кадра WebSocket, выбирающие текст, двоичные данные, продолжение либо управляющее поведение. † |
| `frame_len` | `curl_off_t` | Длина полезных данных в байтах, объявляемая в заголовке нового кадра WebSocket. † |

**Тип результата LMX:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_start_frame ( CURL * curl , unsigned int flags , curl_off_t frame_len )
```

**Нативный результат:** `CURLcode`.

**Форма вызова [`curl_ws_start_frame`](../net.lm2#L2919):**

```lm2
net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

описание

Буферизирует заголовок frame веб-сокета с заданными flag и длиной.
Ошибки, когда предыдущий frame не завершен, например. добавлена ​​не вся payload.

</details>

**Реализация C — варианты исходников:** [ws.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1963) · [ws.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2066)

Источник: [websockets.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2909) · [websockets.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2909)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_0163eb10f6af60f4"></a>
## `fread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Место записи элементов, читаемых из входного потока FILE. † |
| `arg2` | `size_t` | Размер одного элемента потока в байтах. † |
| `arg3` | `size_t` | Запрошенное число элементов передачи потока. † |
| `arg4` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `size_t`.

```c
size_t fread ( void * , size_t , size_t , FILE * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`fread`](../net.lm2#L2967):**

```lm2
net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
```

Источник: [stdcheaders.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:2956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2956)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_91398fd9669fc0ef"></a>
## `fwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @` | Исходные элементы для записи в выходной поток FILE. † |
| `arg2` | `size_t` | Размер одного элемента потока в байтах. † |
| `arg3` | `size_t` | Запрошенное число элементов передачи потока. † |
| `arg4` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `size_t`.

```c
size_t fwrite ( const void * , size_t , size_t , FILE * )
```

**Нативный результат:** `size_t`.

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

**Форма вызова [`fwrite`](../net.lm2#L2463):**

```lm2
net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
```

Источник: [stdcheaders.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-30) · [Адаптер LMX: net.lm2:2452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2452) · [sftpget.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fsftpget.c&lang=ru#line-62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_1899621977d001ce"></a>
## `strcasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `arg2` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |

**Тип результата LMX:** `int`.

```c
int strcasecmp ( const char * , const char * )
```

**Нативный результат:** `int`.

**Форма вызова [`strcasecmp`](../net.lm2#L2140):**

```lm2
net\curl\strcasecmp(input_arg1 input_arg2)
```

Источник: [stdcheaders.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-32) · [Адаптер LMX: net.lm2:2133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)


<a id="method-capi_b62ca0d2b02e9f8c"></a>
## `strncasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `arg2` | `const: @char` | Одна из двух входных строк, сравниваемых без учёта регистра. † |
| `arg3` | `size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
int strncasecmp ( const char * , const char * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`strncasecmp`](../net.lm2#L2376):**

```lm2
net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
```

Источник: [stdcheaders.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=ru#line-33) · [Адаптер LMX: net.lm2:2367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-2367)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)
