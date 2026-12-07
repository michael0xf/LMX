# documents:md4c — справка по методам

Закреплённая версия исходников: `v0.6.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_cc00007eea7cd145"></a>
## `md_html`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `const MD_CHAR *` | Параметр исходного C-объявления. |
| `input_size` | `MD_SIZE` | Параметр исходного C-объявления. |
| `process_output` | `void ( * ) ( const MD_CHAR * , MD_SIZE , void * )` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |
| `parser_flags` | `unsigned` | Параметр исходного C-объявления. |
| `renderer_flags` | `unsigned` | Параметр исходного C-объявления. |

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

**Native result:** `int`.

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

**Форма вызова:**

```lm2
document\markup\md4c\md_html(input := input_input; input_size := input_input_size; process_output := input_process_output; userdata := input_userdata; parser_flags := input_parser_flags; renderer_flags := input_renderer_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [md4c-html.h:43](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L43) · [md4c-html.h:59](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59) · [md2html.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/md4c/md2html/md2html.c#L178)


<a id="method-capi_30bf1b1fd3228f1f"></a>
## `md_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `const MD_CHAR *` | Параметр исходного C-объявления. |
| `size` | `MD_SIZE` | Параметр исходного C-объявления. |
| `parser` | `const MD_PARSER *` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )
```

Проанализируйте документ Markdown, хранящийся в string 'text' размера 'size'. Синтаксический анализатор предоставляет callback, которые необходимо вызывать во время анализа, чтобы вызывающая сторона могла отобразить документ на экране или преобразовать Markdown в другой format.

Ноль возвращается в случае успеха. Если возникает ошибка во время выполнения (например, сбой memory), возвращается -1. Если обработка прерывается из-за того, что какой-либо callback возвращает ненулевое значение, возвращается return value callback.

*****************
** Публичный API ***
******************

**Native result:** `int`.

**Форма вызова:**

```lm2
document\markup\md4c\md_parse(text := input_text; size := input_size; parser := input_parser; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [md4c.c:7334](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.c#L7334) · [md4c.h:479](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L479) · [md4c.h:488](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
