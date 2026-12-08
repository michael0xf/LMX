# documents:md4c — справка по методам

Закреплённая версия исходников: `v0.6.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_cc00007eea7cd145"></a>
## `md_html`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@const_MD_CHAR` | Исходный текст Markdown для преобразования в HTML. † |
| `input_size` | `MD_SIZE` | Длина или размер данных, на которые ссылается `input`. † |
| `process_output` | `md_html_process_output_callback` | Обработчик получения каждого созданного текстового фрагмента HTML. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `parser_flags` | `uint` | Маска настроек диалекта Markdown и расширений разбора. † |
| `renderer_flags` | `uint` | Настройки преобразования в HTML, управляющие форматированием вывода и обработкой сущностей. † |

**Тип результата LMX:** `int`.

```c
int md_html ( const MD_CHAR * input , MD_SIZE input_size , void ( * process_output ) ( const MD_CHAR * , MD_SIZE , void * ) , void * userdata , unsigned parser_flags , unsigned renderer_flags )
```

Преобразуйте Markdown в HTML.

Обратите внимание: генерируется только содержимое тега. Вызывающая сторона должна вручную сгенерировать верхний/нижний колонтитул HTML до/после вызова md_html().

Ввод Params и input_size определяют ввод Markdown.
callback process_output() вызывается с фрагментами вывода HTML.
(Типичная реализация может просто выводить byte в файл или добавлять их в какой-либо buffer).
Пользовательские данные Param просто передаются обратно в callback process_output().
Параметр parser_flags — это flag из md4c.h, передаваемые в md_parse().
Параметр render_flags — это bitmask MD_HTML_FLAG_xxxx.

Возвращает -1 в случае ошибки (если md_parse() завершается неудачно.) Возвращает 0 в случае успеха.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Markdown из stdin или указанного файла.

**Форма вызова [`md_html`](../document.lm2#L68719):**

```lm2
document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [md4c-html.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=ru#line-618)

Источник: [md4c-html.h:43](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L43) · [md4c-html.h:59](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59) · [md2html.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/md4c/md2html/md2html.c#L178)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Репозиторий: md4c: md_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)


<a id="method-capi_30bf1b1fd3228f1f"></a>
## `md_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@const_MD_CHAR` | Исходный текст Markdown для разбора в события блоков и фрагментов. † |
| `size` | `MD_SIZE` | Число исходных кодовых единиц, переданных разборщику Markdown. † |
| `parser` | `@const_MD_PARSER` | Настройки разборщика с флагами диалекта и обработчиками блоков, фрагментов, текста и диагностики. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )
```

Проанализируйте документ Markdown, хранящийся в string 'text' размера 'size'. Синтаксический анализатор предоставляет callback, которые необходимо вызывать во время анализа, чтобы вызывающая сторона могла отобразить документ на экране или преобразовать Markdown в другой format.

Ноль возвращается в случае успеха. Если возникает ошибка во время выполнения (например, сбой memory), возвращается -1. Если обработка прерывается из-за того, что какой-либо callback возвращает ненулевое значение, возвращается return value callback.

*****************
** Публичный API ***
******************

**Нативный результат:** `int`.

**Форма вызова [`md_parse`](../document.lm2#L68738):**

```lm2
document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [md4c.c:7339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7339)

Источник: [md4c.c:7334](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.c#L7334) · [md4c.h:479](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L479) · [md4c.h:488](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Репозиторий: md4c: md_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
