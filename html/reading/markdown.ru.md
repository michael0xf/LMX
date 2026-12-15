<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown)

**К разделам полной справки:** [md\_html](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_cc00007eea7cd145) · [md\_parse](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_30bf1b1fd3228f1f) · [md\_parse](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_30bf1b1fd3228f1f) · [md\_html](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_cc00007eea7cd145)

<a id="reading-content"></a>

# Как Markdown помогает писать связные документы

Черновик должен оставаться понятным и в редакторе, и на готовой странице. Markdown использует привычные знаки, чтобы сохранить оба способа чтения.

## Структура прежде украшения

Заголовки делят текст на смысловые части, списки собирают однородные пункты, ссылки связывают документы. Эти знаки преобразуются в представление, которое умеет показывать сайт. Хороший исходник позволяет увидеть ход мысли без предварительного rendering. Уровни заголовков должны отражать вложенность темы, а не только желаемый размер букв.

![Один исходник, готовая страница](images/markdown-1.ru.svg)

Смысловые обозначения превращаются в структуру отображения.

<a id="reading-quote-1"></a>

> Другой ключевой целью проектирования была readability: язык должен читаться как есть и не выглядеть размеченным tags или formatting instructions. Это отличает его от «более тяжёлых» markup languages, таких как Rich Text Format, HTML и даже wikitext, где заметные inline tags и formatting instructions могут затруднять чтение человеком.

[Источник: Markdown](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).


## Один текст, разные диалекты

Таблицы, примечания и специальные блоки поддерживаются неодинаково. Поэтому документ нужно проверять именно тем обработчиком, который используется для публикации. Фрагменты кода отделяют от обычного текста, чтобы служебные знаки не стали разметкой. Относительные ссылки удобны в репозитории, но их разрешение зависит от положения файла и правил сборки сайта.

<a id="reading-connection-html-dom"></a>

После преобразования Markdown браузер работает с [HTML и DOM](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-content), а не с исходными звёздочками и отступами.

![Несколько путей к одному объяснению](images/markdown-2.ru.svg)

Общая статья не требует копирования текста; явные обратные ссылки сохраняют контекст читателя.

<a id="reading-quote-2"></a>

> По мере быстрого роста популярности Markdown появилось множество implementations. Главным стимулом была потребность в дополнительных возможностях: tables, footnotes, definition lists и Markdown внутри HTML blocks.

[Источник: Markdown](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).


## Навигация делает текст связным

Ссылка с описанием темы помогает выбрать следующий шаг лучше, чем «сюда». Иллюстрации требуют подписи и альтернативного описания. Если несколько разделов ведут к одной статье, стоит сохранить пути возвращения к каждому контексту. Тогда справочник превращается в сеть объяснений, а сам текст остаётся пригодным для чтения по порядку.

<a id="reading-connection-pdf-print"></a>

Для печати важен следующий переход: [PDF](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-content) фиксирует размещение документа на страницах.

<a id="reading-sources"></a>

## Источники, переводы и права

<a id="reading-source-1"></a>

1. **Markdown** — [выбранное место статьи](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability), [авторы и история изменений](https://en.wikipedia.org/wiki/Markdown?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

<a id="reading-source-2"></a>

2. **Markdown** — [выбранное место статьи](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly), [авторы и история изменений](https://en.wikipedia.org/wiki/Markdown?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, перечисленные источники, лицензию и собственные изменения. Все рисунки здесь созданы заново; изображения из чужих статей не копировались.

<details>
<summary>Все связанные материалы из справки (8)</summary>

Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. DevDocs объединяет документацию разных проектов: её условия следует смотреть у соответствующего upstream. Приведённые ниже ссылки не переносят чужую документацию или код под лицензию этой страницы.

- [Адаптер LMX: document.lm2:68090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68090)
- [Адаптер LMX: document.lm2:68111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68111)
- [Исходник C: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59)
- [Исходник C: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Репозиторий: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
- [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown)

</details>

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing) · [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru#reading-connection-markdown) · [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru#reading-connection-markdown)

**К разделам полной справки:** [md\_html](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_cc00007eea7cd145) · [md\_parse](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.ru.md&lang=ru#method-capi_30bf1b1fd3228f1f) · [md\_parse](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_30bf1b1fd3228f1f) · [md\_html](../read.html?doc=html/operators/document-markup.ru.md&lang=ru#reading-method-capi_cc00007eea7cd145)
