# documents:md4c — справка по методам

Закреплённая версия исходников: `v0.6.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `md_parse`

Передадим MD4C три байта `# H`. Обработчики разборщика `parser` собирают события в `events` и возвращают 0, разрешая продолжить чтение.

```lm2
ReadHeading:
    const: @document\markup\md4c\MD_CHAR: markdown
    const: @document\markup\md4c\MD_PARSER: parser
    @: events
    return: int
    run:
        document\markup\md4c\MD_SIZE: length := 3
        return: document\markup\md4c\md_parse(markdown length parser events)
```

Код 0 означает успешное завершение. Пять событий открывают документ и заголовок, передают текст H и закрывают обе структуры.

[`md_parse`](#method-capi_30bf1b1fd3228f1f)

## Практические примеры

- [Преобразовать Markdown в HTML](#scenario-more_data_md4c_html)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_cc00007eea7cd145"></a>
## `md_html`

Преобразуйте Markdown в HTML.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @MD_CHAR` | Исходный текст Markdown для преобразования в HTML. † |
| `input_size` | `MD_SIZE` | Длина или размер данных, на которые ссылается `input`. † |
| `process_output` | `md_html_process_output_callback` | Обработчик получения каждого созданного текстового фрагмента HTML. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `parser_flags` | `uint` | Маска настроек диалекта Markdown и расширений разбора. † |
| `renderer_flags` | `uint` | Настройки преобразования в HTML, управляющие форматированием вывода и обработкой сущностей. † |

**Тип результата LMX:** `int`.

```c
int md_html ( const MD_CHAR * input , MD_SIZE input_size , void ( * process_output ) ( const MD_CHAR * , MD_SIZE , void * ) , void * userdata , unsigned parser_flags , unsigned renderer_flags )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

/* Parse the document. This shall call our callbacks provided via the
 * md_renderer_t structure. */
t0 = clock();

ret = md_html(buf_in.data, (MD_SIZE)buf_in.size, process_output,
            (void*) &buf_out, p_flags, r_flags);

t1 = clock();
if(ret != 0) {
    fprintf(stderr, "Parsing failed.\n");
    goto out;
}
```

Текст Markdown поступает из указанного файла или со стандартного ввода. Лицензия примера — MIT.

**Форма вызова [`md_html`](../document.lm2#L69544):**

```lm2
document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание: генерируется только содержимое тега. Вызывающая сторона должна вручную сгенерировать верхний/нижний колонтитул HTML до/после вызова md_html().

Ввод Params и input_size определяют ввод Markdown.
callback process_output() вызывается с фрагментами вывода HTML.
(Типичная реализация может просто выводить byte в файл или добавлять их в какой-либо buffer).
Пользовательские данные Param просто передаются обратно в callback process_output().
Параметр parser_flags — это flag из md4c.h, передаваемые в md_parse().
Параметр render_flags — это bitmask MD_HTML_FLAG_xxxx.

Возвращает -1 в случае ошибки (если md_parse() завершается неудачно.) Возвращает 0 в случае успеха.

</details>

**Реализация C:** [md4c-html.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=ru#line-618)

Источник: [md4c-html.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69528) · [md4c-html.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69528) · [md2html.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmd4c%2Fmd2html%2Fmd2html.c&lang=ru#line-178)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Исходник C: md4c-html.h:59 (md4c: md_html)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69528)

<a id="scenario-more_data_md4c_html"></a>
**Преобразовать Markdown в HTML**

Преобразуем абзац с выделением и амперсандом. Обработчик вывода собирает поступающие части HTML в ограниченный буфер и проверяет запас перед каждым копированием.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_md4c.lm2"

Md4CHtml:
    return: int
    run:
        []char: markdown := "Hello **world** & friends.\n\0"
        Md4cNative\OutputBuffer: output
        Standard\memset(@output, 0, sizeof(output))
        Standard\assert(document\markup\md_html(@markdown[0], (cast: (document\markup\md4c\MD_SIZE) Standard\strlen(@markdown[0])), Md4cNative\outputCallback(), @output, 0, 0) = 0)
        Standard\assert(Standard\strcmp(@output\text[0], "<p>Hello <strong>world</strong> &amp; friends.</p>\n") = 0)
        Standard\puts("<p>Hello <strong>world</strong> &amp; friends.</p>")
        return: 0
```

Результат содержит strong для выделения и &amp; для амперсанда. Сравнение полной строки проверяет также перенос строки в конце абзаца.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_30bf1b1fd3228f1f"></a>
## `md_parse`

Проанализируйте документ Markdown, хранящийся в string 'text' размера 'size'. Синтаксический анализатор предоставляет callback, которые необходимо вызывать во время анализа, чтобы вызывающая сторона могла отобразить документ на экране или преобразовать Markdown в другой format.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @MD_CHAR` | Исходный текст Markdown для разбора в события блоков и фрагментов. † |
| `size` | `MD_SIZE` | Число исходных кодовых единиц, переданных разборщику Markdown. † |
| `parser` | `const: @MD_PARSER` | Настройки разборщика с флагами диалекта и обработчиками блоков, фрагментов, текста и диагностики. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )
```

**Нативный результат:** `int`.

**Форма вызова [`md_parse`](../document.lm2#L69564):**

```lm2
document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ноль возвращается в случае успеха. Если возникает ошибка во время выполнения (например, сбой memory), возвращается -1. Если обработка прерывается из-за того, что какой-либо callback возвращает ненулевое значение, возвращается return value callback.

*****************
** Публичный API ***
******************

</details>

**Реализация C:** [md4c.c:7339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7339)

Источник: [md4c.c:7334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7334) · [md4c.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69549) · [md4c.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69549)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Исходник C: md4c.h:488 (md4c: md_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69549)
