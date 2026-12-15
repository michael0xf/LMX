<details>
<summary>Связанные материалы (8)</summary>

- [LMX adapter: document.lm2:68090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68090)
- [LMX adapter: document.lm2:68111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68111)
- [Исходник C: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59)
- [Исходник C: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Репозиторий: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
- [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown)

<a id="reading-content"></a>

# Как Markdown помогает писать связные документы

Черновик должен оставаться понятным и в редакторе, и на готовой странице. Markdown использует привычные знаки, чтобы сохранить оба способа чтения.

## Структура прежде украшения

Заголовки делят текст на смысловые части, списки собирают однородные пункты, ссылки связывают документы. Эти знаки преобразуются в представление, которое умеет показывать сайт. Хороший исходник позволяет увидеть ход мысли без предварительного rendering. Уровни заголовков должны отражать вложенность темы, а не только желаемый размер букв.

<a id="reading-figure-1"></a>

![Один исходник, готовая страница](images/markdown-1.ru.svg)

Смысловые обозначения превращаются в структуру отображения.

<a id="reading-quote-1"></a>

> Другой ключевой целью проектирования была readability: язык должен читаться как есть и не выглядеть размеченным tags или formatting instructions. Это отличает его от «более тяжёлых» markup languages, таких как Rich Text Format, HTML и даже wikitext, где заметные inline tags и formatting instructions могут затруднять чтение человеком.

перевод [Другой ключевой целью проектирования была readability: язык должен…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).


## Один текст, разные диалекты

Таблицы, примечания и специальные блоки поддерживаются неодинаково. Поэтому документ нужно проверять именно тем обработчиком, который используется для публикации. Фрагменты кода отделяют от обычного текста, чтобы служебные знаки не стали разметкой. Относительные ссылки удобны в репозитории, но их разрешение зависит от положения файла и правил сборки сайта.

<a id="reading-connection-html-dom"></a>

После преобразования Markdown браузер работает с [HTML и DOM](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-content), а не с исходными звёздочками и отступами.

<a id="reading-figure-3"></a>

![Один source может выглядеть по-разному](images/markdown-3.ru.svg)

Условный processor A поддерживает table extension, а processor B оставляет эту запись обычным текстом. Проверка публикации нужна с тем processor, который действительно собирает сайт: одинаковый source не гарантирует одинакового набора расширений.

<a id="reading-quote-2"></a>

> По мере быстрого роста популярности Markdown появилось множество implementations. Главным стимулом была потребность в дополнительных возможностях: tables, footnotes, definition lists и Markdown внутри HTML blocks.

перевод [По мере быстрого роста популярности Markdown появилось множество…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).


## Навигация делает текст связным

Ссылка с описанием темы помогает выбрать следующий шаг лучше, чем «сюда». Иллюстрации требуют подписи и альтернативного описания. Если несколько разделов ведут к одной статье, стоит сохранить пути возвращения к каждому контексту. Тогда справочник превращается в сеть объяснений, а сам текст остаётся пригодным для чтения по порядку.

<a id="reading-connection-pdf-print"></a>

Для печати важен следующий переход: [PDF](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-content) фиксирует размещение документа на страницах.

<a id="reading-figure-2"></a>

![Несколько путей к одному объяснению](images/markdown-2.ru.svg)

Общая статья не требует копирования текста; явные обратные ссылки сохраняют контекст читателя.

## Одинаковые знаки меняют роль по context

Inline parsing разбирает emphasis, links и code spans внутри текстового блока. Block parsing сначала определяет headings, lists, paragraphs и code blocks. Поэтому backticks способны сделать звёздочки буквальным содержимым. Эта последовательность полезнее набора трюков с заменой символов: сначала выясняется структура, затем смысл знаков внутри неё. При переносе между dialects стоит проверять несколько характерных фрагментов, особенно lists и embedded HTML. [CommonMark](https://spec.commonmark.org/0.31.2/#characters-and-lines).

<a id="reading-quote-3"></a>

> Любая последовательность characters является допустимым CommonMark document.

перевод [Любая последовательность characters является допустимым CommonMark document…](https://spec.commonmark.org/0.31.2/#characters-and-lines).


<a id="reading-example-markdown-emphasis"></a>

### Вывести emphasis

source содержит шесть bytes *moon*; output_callback принимает output chunks, userdata — его живой context.

```lmx
document\markup\md4c\md_html(source 6 output_callback userdata 0 0)
```

MD4C выдаёт HTML с em внутри paragraph. Output может приходить несколькими chunks: callback использует их длины, не предполагая одну NUL-terminated string.

Пример и операции: [document\\markup\\md4c\\md\_html](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68106).

<a id="reading-figure-4"></a>

![Звёздочки становятся emphasis](images/markdown-4.ru.svg)

Reader видит выделенное moon, а не сами delimiters.

<a id="reading-example-markdown-literal"></a>

### Показать звёздочки как текст

source содержит восемь bytes `*moon*`, включая два backticks; callback и userdata настроены как выше.

```lmx
document\markup\md4c\md_html(source 8 output_callback userdata 0 0)
```

Теперь *moon* оказывается внутри code span, фрагмента inline code. Внутренние звёздочки видны читателю и не обозначают emphasis.

Пример и операции: [document\\markup\\md4c\\md\_html](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68106).

<a id="reading-figure-5"></a>

![Backticks сохраняют звёздочки](images/markdown-5.ru.svg)

Code span меняет роль внутренних знаков.

## Markdown source может кормить разные инструменты

Renderer превращает parsed structure в HTML или другой формат. Тот же parser может вместо этого собрать navigation tree, список headings и вложенных разделов, либо проверить links. Не обязательно сначала выпускать HTML, а потом снова разбирать его ради этой информации. Для воспроизводимого документа фиксируют dialect, parser options и правила генерации anchors, адресов конкретных headings: от них зависит, переживут ли внутренние ссылки следующую сборку.

<a id="reading-example-markdown-events"></a>

### Разобрать структуру без вывода HTML

source содержит Markdown, source_size задаёт длину. parser — MD_PARSER с callbacks для blocks, spans и text; userdata хранит состояние обхода.

```lmx
document\markup\md4c\md_parse(source source_size parser userdata)
```

Так можно собрать список headings, не вырезая их regex из HTML. Parser events сообщают структуру; приложение само решает, какой результат построить.

Пример и операции: [document\\markup\\md4c\\md\_parse](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68126).

<a id="reading-figure-6"></a>

![Одно дерево — два результата](images/markdown-6.ru.svg)

Callbacks позволяют выбрать нужный результат без промежуточного HTML.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown)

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
<summary>Связанные материалы (8)</summary>

- [LMX adapter: document.lm2:68090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68090)
- [LMX adapter: document.lm2:68111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68111)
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
