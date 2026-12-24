<details>
<summary>Связанные материалы (6)</summary>

- [Исходник C: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59)
- [Исходник C: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Репозиторий: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
- [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown) · [Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-connection-markdown) · [Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-connection-markdown) · [Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-connection-markdown)

<a id="reading-content"></a>

# Как Markdown помогает писать связные документы

Черновик должен оставаться понятным и в редакторе, и на готовой странице. Markdown — текстовая запись структуры документа с помощью привычных знаков — позволяет читать содержание ещё до публикации. Знаки помогают видеть ход мысли, а не только украшают результат.

## Структура видна уже в исходнике

Heading — заголовок раздела, list — список однородных пунктов, link — переход к другому месту. Markdown обозначает их без обилия tags, явных меток разметки вроде HTML. Rendering превращает исходную запись в отображаемое представление, но связный документ должен читаться и до этого шага. Уровни headings отражают вложенность темы. В цитате readability означает именно удобство чтения исходного текста; HTML и wikitext приведены как другие способы записать разметку.

<a id="reading-connection-unicode-text"></a>

Исходный Markdown остаётся [Unicode text](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-content), текстом с числовыми кодами символов. Видимый знак, code point — такой числовой код — и позиция byte поэтому могут отличаться даже до разбора разметки.

<a id="reading-figure-1"></a>

![Один исходник, готовая страница](images/markdown-1.ru.svg)

Смысловые обозначения превращаются в структуру отображения.

<a id="reading-quote-1"></a>

> Другой ключевой целью проектирования была readability: язык должен читаться как есть и не выглядеть размеченным tags или formatting instructions. Это отличает его от «более тяжёлых» markup languages, таких как Rich Text Format, HTML и даже wikitext, где заметные inline tags и formatting instructions могут затруднять чтение человеком.

перевод [Другой ключевой целью проектирования была readability: язык должен…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).


## Что зависит от варианта Markdown

Dialect — конкретный вариант правил Markdown. CommonMark задаёт подробную спецификацию таких правил. Extension расширяет их, например добавляя tables, таблицы, или footnotes, сноски. Parser разбирает source, исходный текст, по выбранным правилам; renderer строит из результата HTML или другой формат. Processor на рисунке — инструмент такой обработки. Поэтому красивый preview, предварительный просмотр, в одном редакторе не обещает такой же страницы на сайте. Проверять нужно тем же parser и с теми же options, настройками, которые использует публикация. Особенно это заметно на lists, tables и встроенных HTML blocks.

<a id="reading-connection-html-dom"></a>

После преобразования browser работает с [HTML и DOM](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-content), разметкой страницы и её деревом объектов, а не с исходными звёздочками Markdown.

<a id="reading-connection-configuration"></a>

Выбор dialect похож на выбор [формата configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-content): одинаковые видимые знаки ещё не гарантируют одинаковых правил разбора и типов результата.

<a id="reading-figure-3"></a>

![Один source может выглядеть по-разному](images/markdown-3.ru.svg)

Условный processor A поддерживает table extension, а processor B оставляет эту запись обычным текстом. Проверка публикации нужна с тем processor, который действительно собирает сайт: одинаковый source не гарантирует одинакового набора расширений.

<a id="reading-quote-2"></a>

> По мере быстрого роста популярности Markdown появилось множество implementations. Главным стимулом была потребность в дополнительных возможностях: tables, footnotes, definition lists и Markdown внутри HTML blocks.

перевод [По мере быстрого роста популярности Markdown появилось множество…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).


## Ссылки продолжают ход мысли

Anchor — адрес конкретного места внутри документа, например heading. Relative link задаёт путь относительно текущего файла; при публикации правила путей могут измениться. Вместо «сюда» полезно назвать, какое объяснение ждёт читателя. Если к одной статье ведут разные темы, обратные ссылки сохраняют эти связи без копирования текста. У иллюстрации нужны пояснение и alt text — текстовая замена изображения для случаев, когда его нельзя увидеть. Тогда навигация помогает читать по порядку и выбирать ответвления.

<a id="reading-connection-pdf-print"></a>

Для печати [PDF](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-content) фиксирует layout, размещение документа на страницах. Переход от структуры Markdown к такому размещению требует отдельного шага.

<a id="reading-figure-2"></a>

![Несколько путей к одному объяснению](images/markdown-2.ru.svg)

Общая статья не требует копирования текста; явные обратные ссылки сохраняют контекст читателя.

## Контекст меняет роль знаков

Block parsing сначала выделяет paragraphs и code blocks — абзацы и блоки кода, — а также headings и lists. Inline parsing разбирает внутри них emphasis, выделение текста, links и code spans, короткие фрагменты кода. Backticks, обратные кавычки, делают звёздочки буквальным содержимым code span. В примерах MD4C выдаёт результат через callback, переданную библиотеке функцию; output chunks — части результата, userdata — состояние приложения для callback. Их длины передаются явно: отдельный chunk не обязан быть строкой с NUL, завершающим нулевым byte.

<a id="reading-connection-patterns-parsing"></a>

Разделение blocks и inline parts — конкретный случай [parsing по grammar](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-content): контекст определяет, какое правило применяется к очередному знаку.

<a id="reading-quote-3"></a>

> Любая последовательность characters является допустимым CommonMark document.

перевод [Любая последовательность characters является допустимым CommonMark document…](https://spec.commonmark.org/0.31.2/#characters-and-lines).

Сравните `# Луна` и `#Луна`. В первом случае после решётки есть пробел и CommonMark распознаёт заголовок. Во втором получится обычный абзац. Если оглавление пропустило строку, посмотрите, какой [узел разметки](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#purpose-nodes) получился при разборе.


<a id="reading-example-markdown-emphasis"></a>

### Как выделенное слово выглядит в HTML

source содержит шесть bytes *moon*; output_callback принимает output chunks, userdata — его живой context.

```lmx
source :[]char "*moon*\0"
Md4cNative.OutputBuffer: output
document.markup\md4c\md_html(@source[0] 6 Md4cNative.outputCallback() @output 0 0)
```

MD4C выдаёт HTML с em внутри paragraph. Output может приходить несколькими chunks: callback использует их длины, не предполагая одну NUL-terminated string.

<a id="reading-figure-4"></a>

![Звёздочки становятся emphasis](images/markdown-4.ru.svg)

Reader видит выделенное moon, а не сами delimiters.

<a id="reading-example-markdown-literal"></a>

### Показать звёздочки как текст

source содержит восемь bytes `*moon*`, включая два backticks; callback и userdata настроены как выше.

```lmx
source :[]char "`*moon*`\0"
Md4cNative.OutputBuffer: output
document.markup\md4c\md_html(@source[0] 8 Md4cNative.outputCallback() @output 0 0)
```

Теперь *moon* оказывается внутри code span, фрагмента inline code. Внутренние звёздочки видны читателю и не обозначают emphasis.

<a id="reading-figure-5"></a>

![Backticks сохраняют звёздочки](images/markdown-5.ru.svg)

Code span меняет роль внутренних знаков.

## Одно дерево может дать разные результаты

В CommonMark любая последовательность символов допускает разбор, но это не гарантирует намерение автора: неподдержанная table может остаться обычным абзацем. Полученную структуру можно использовать не только для rendering. Parser events, сообщения о найденных частях, позволяют собрать navigation tree — дерево headings и вложенных разделов — или проверить links до выпуска HTML. Для устойчивых ссылок фиксируют dialect, options и способ образования anchors. Один source тогда питает несколько согласованных инструментов.

<a id="reading-example-markdown-events"></a>

### Разобрать структуру без вывода HTML

Фрагмент передаёт Markdown `*moon*` длиной 6. parser — MD_PARSER с callbacks; userdata здесь 0.

```lmx
source :[]char "*moon*"
parser :document.markup\md4c\MD_PARSER
document.markup\md4c\md_parse(@source[0] 6 @parser 0)
```

Так можно собрать список headings, не вырезая их regex из HTML. Parser events сообщают структуру; приложение само решает, какой результат построить.

<a id="reading-figure-6"></a>

![Одно дерево — два результата](images/markdown-6.ru.svg)

Callbacks позволяют выбрать нужный результат без промежуточного HTML.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown) · [Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-connection-markdown) · [Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-connection-markdown) · [Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-connection-markdown)

**К разделам полной справки:** [md\_html](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_cc00007eea7cd145) · [md\_parse](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_30bf1b1fd3228f1f) · [md\_parse](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_30bf1b1fd3228f1f) · [md\_html](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_cc00007eea7cd145)

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Markdown — перевод [Другой ключевой целью проектирования была readability: язык должен…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).

<a id="reading-source-2"></a>

2. Markdown — перевод [По мере быстрого роста популярности Markdown появилось множество…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).

<a id="reading-source-3"></a>

3. CommonMark 0.31.2 — Characters and lines — перевод [Любая последовательность characters является допустимым CommonMark document…](https://spec.commonmark.org/0.31.2/#characters-and-lines).

<details>
<summary>Связанные материалы (6)</summary>

- [Исходник C: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59)
- [Исходник C: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Репозиторий: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
- [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown)

</details>


Wikipedia contributors: [Markdown — авторы и история изменений](https://en.wikipedia.org/wiki/Markdown?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

John MacFarlane and CommonMark contributors: [CommonMark 0.31.2 — Characters and lines](https://spec.commonmark.org/0.31.2/). [Условия источника](https://creativecommons.org/licenses/by-sa/4.0/).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
