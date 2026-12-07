# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Имя/namespace элемента или атрибута, текст и его длина; format получает значения форматирования. Indent/quotechar/standalone задают форму XML-вывода. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L109030)

  Освободить все ресурсы, связанные с автором

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeTextWriter(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L441) · [xmlwriter.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6f964c6f06adf350).

- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L107756)

  Конструкторы и деструктор

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriter(out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L157) · [xmlwriter.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a366f744942abbe8).

- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L106213)

  Создайте новую structure xmlTextWriter с `doc` в качестве вывода.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterDoc(doc := input_doc; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L329) · [xmlwriter.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_322d9762552e0acb).

- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L98049)

  Создайте новую structure xmlTextWriter с `uri` в качестве вывода.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterFilename(uri := input_uri; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L217) · [xmlwriter.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f300d6ea54c56519).

- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L100508)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterMemory(buf := input_buf; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f440a3c1dcc377db).

- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L103541)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterPushParser(ctxt := input_ctxt; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9e86eef5c6dd226d).

- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L101668)

  Создайте новую structure xmlTextWriter с `doc` в качестве выходных данных, начиная с `node`.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterTree(doc := input_doc; node := input_node; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L386) · [xmlwriter.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12b9cc3105653c08).

- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L108923)

  Очищает и закрывает output buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterClose(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:4089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4089) · [xmlwriter.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bf1b107c2a55d00c).

- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L108930)

  Завершите текущий элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndAttribute(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1847) · [xmlwriter.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7b219363f4f15c0).

- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L108937)

  Завершите раздел xml CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndCDATA(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2586) · [xmlwriter.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efff81943ea33e80).

- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L108944)

  Завершить текущий комментарий XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndComment(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L768) · [xmlwriter.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d72d942b01a0c37).

- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L108979)

  Завершить XML-документ. Все открытые элементы закрываются, а содержимое сбрасывается на выход.

  **Результат:** записанные byte или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDocument(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L597) · [xmlwriter.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2aa374913e5915f).

- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L108986)

  Завершите текущий элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndElement(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1066) · [xmlwriter.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dbcd6bd04f5d285b).

- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L108993)

  Завершите текущий XML PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndPI(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2372) · [xmlwriter.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c1cfc730847821d).

- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L109000)

  разное

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterFlush(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:4067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4067) · [xmlwriter.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4dd08a59b906a586).

- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L109007)

  Завершите текущий элемент XML. Записывает закрывающий тег, даже если элемент пуст.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterFullEndElement(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1156) · [xmlwriter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf5620fb7538f0fd).

- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L105617)

  Отступ

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndent(writer := input_writer; indent := input_indent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:4417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4417) · [xmlwriter.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dba8415bb8a9a184).

- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L105576)

  Установить отступ string.

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndentString(writer := input_writer; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4436) · [xmlwriter.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7400c859c4f0b15).

- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L105603)

  Установите символ, используемый для цитирования атрибутов.

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetQuoteChar(writer := input_writer; quotechar := input_quotechar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:4459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4459) · [xmlwriter.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c76b122887941fe7).

- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L105539)

  Атрибуты

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttribute(writer := input_writer; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1686) · [xmlwriter.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c4c1b9751481adc7).

- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L105126)

  Запустите атрибут xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttributeNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1748) · [xmlwriter.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51d6c54f1f9dc74c).

- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L109014)

  CDATA

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartCDATA(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2509) · [xmlwriter.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_445775d7c72902ae).

- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L109021)

  Комментарии

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartComment(writer := input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L686) · [xmlwriter.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_42df5c5263484510).

- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L105488)

  Документ

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDocument(writer := input_writer; version := input_version; encoding := input_encoding; standalone := input_standalone)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L477) · [xmlwriter.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6f1ad92701837bd4).

- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L105563)

  Элементы

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElement(writer := input_writer; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L906) · [xmlwriter.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d70c0ea22e04b775).

- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L105136)

  Запустите элемент xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElementNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L999) · [xmlwriter.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ec99a7302cd4bec).

- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L105589)

  PI's

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartPI(writer := input_writer; target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2277) · [xmlwriter.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_70f43218b35103d1).

- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L105219)

  Напишите атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttribute(writer := input_writer; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1947) · [xmlwriter.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12394be7de5ff0c8).

- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L105192)

  Напишите атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttributeNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2044) · [xmlwriter.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bd79abee99e49b98).

- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L105395)

  Напишите XML-текст в кодировке base64.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  Примечание. Никакая проверка безопасности длины данных не производится. Эта проверка должна происходить вне этого вызова: вызывающая сторона должна лучше знать фактические данные и то, достигли ли они конца buffer или нет.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBase64(writer := input_writer; data := input_data; start := input_start; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1547) · [xmlwriter.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0409ee84414de91d).

- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L105405)

  Напишите XML-текст в кодировке BinHex.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBinHex(writer := input_writer; data := input_data; start := input_start; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1640) · [xmlwriter.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60469bf6ec859a17).

- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L105502)

  Напишите XML CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteCDATA(writer := input_writer; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2678) · [xmlwriter.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08e95ffd135b1431).

- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L105510)

  Напишите комментарий в формате XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteComment(writer := input_writer; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L876) · [xmlwriter.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f4f947d61970eda).

- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L105246)

  Напишите элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElement(writer := input_writer; name := input_name; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2138) · [xmlwriter.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a47cbc874f0db43).

- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L105203)

  Напишите элемент xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElementNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2237) · [xmlwriter.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e5c0476d3b338007).

- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74)

  Атрибуты удобных function

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L203) · [xmlwriter.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4209693626ab5d74).

- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4bb53c15b801076).

- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992)

  CDATA удобные function

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L285) · [xmlwriter.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f810a9ca559ef992).

- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2766b5505befa70).

- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc)

  Удобные function элементов

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L104) · [xmlwriter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d643f76b34902ffc).

- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b81ec6489c863e6f).

- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5)

  PI удобные function

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L256) · [xmlwriter.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_081eaaf6ea14dce5).

- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b)

  Текст

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L148) · [xmlwriter.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f85729d097a805b).

- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlwriter.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d658fc9a698e6d2c).

- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L105261)

  Напишите XML PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWritePI(writer := input_writer; target := input_target; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2475) · [xmlwriter.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed5c3f84f146df1e).

- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L105518)

  Напишите необработанный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRaw(writer := input_writer; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1342) · [xmlwriter.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_001db19dfc4ffded).

- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L105320)

  Напишите XML-текст. TODO: а как насчет сущностей и специальных символов??

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRawLen(writer := input_writer; content := input_content; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1288) · [xmlwriter.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_384f8b7fd1dd37dc).

- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L105526)

  Напишите XML-текст.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteString(writer := input_writer; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1409) · [xmlwriter.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb5942106a8fce7c).

- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L105423)

  Напишите форматированный атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttribute(writer := input_writer; name := input_name; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1917) · [xmlwriter.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0612086db41bb0d).

- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L105363)

  Напишите отформатированный атрибут xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttributeNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2009) · [xmlwriter.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21c51a6288be8c15).

- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L105277)

  Напишите XML-файл в формате CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatCDATA(writer := input_writer; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2650) · [xmlwriter.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34ad78704ab11f1b).

- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L105286)

  Напишите комментарий в формате XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatComment(writer := input_writer; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L845) · [xmlwriter.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_154ae328099b0bc9).

- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L105453)

  Напишите отформатированный элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElement(writer := input_writer; name := input_name; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2108) · [xmlwriter.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1716460a78ed5bd).

- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L105375)

  Напишите отформатированный элемент XML с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElementNS(writer := input_writer; prefix := input_prefix; name := input_name; namespaceURI := input_namespaceURI; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2202) · [xmlwriter.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_85f6b6be13e9579e).

- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L105470)

  Напишите XML-файл в формате PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatPI(writer := input_writer; target := input_target; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2445) · [xmlwriter.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a417bac402a16d81).

- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L105295)

  Напишите форматированный необработанный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatRaw(writer := input_writer; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1260) · [xmlwriter.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4b35e4024f4f4262).

- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L105304)

  Напишите форматированный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatString(writer := input_writer; format := input_format; argptr := input_argptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlwriter.c:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1381) · [xmlwriter.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99312b0b5c0d0b41).

### Каноническое представление

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Режим канонизации, список включаемых namespace-префиксов и признак комментариев. Nodes/callback выбирают видимые узлы; buf/doc_txt_ptr получает результат. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L101605)

  Сбрасывает канонизированное изображение данного документа XML в memory. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** количество byte, записанных в случае успеха, или отрицательное значение в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlC14NDocDumpMemory(doc := input_doc; nodes := input_nodes; mode := input_mode; inclusive_ns_prefixes := input_inclusive_ns_prefixes; with_comments := input_with_comments; doc_txt_ptr := input_doc_txt_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [c14n.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1929) · [c14n.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b99d2abfcb89f538).

- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L101553)

  Сбрасывает канонизированное изображение данного документа XML в файл. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** количество byte записанного успеха или отрицательное значение в случае неудачи

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlC14NDocSave(doc := input_doc; nodes := input_nodes; mode := input_mode; inclusive_ns_prefixes := input_inclusive_ns_prefixes; with_comments := input_with_comments; filename := input_filename; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [c14n.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1995) · [c14n.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef50975a63be125a).

- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L101579)

  Сбрасывает канонизированное изображение данного документа XML в предоставленный buffer. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** неотрицательное значение в случае успеха или отрицательное значение в случае неудачи

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlC14NDocSaveTo(doc := input_doc; nodes := input_nodes; mode := input_mode; inclusive_ns_prefixes := input_inclusive_ns_prefixes; with_comments := input_with_comments; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [c14n.c:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1896) · [c14n.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dea37c9eaf9b2cb1).

- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L101337)

  Сбрасывает канонизированное изображение данного документа XML в предоставленный buffer. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** неотрицательное значение в случае успеха или отрицательное значение в случае неудачи

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlC14NExecute(doc := input_doc; is_visible_callback := input_is_visible_callback; user_data := input_user_data; mode := input_mode; inclusive_ns_prefixes := input_inclusive_ns_prefixes; with_comments := input_with_comments; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [c14n.c:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1795) · [c14n.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1298cc12afd044f4).

### Сохранение дерева и вывод узла

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L100358)

  Сериализуйте узел XML в узел xmlBuf.

  **Результат:** количество byte, записанных в buffer, в случае ошибки возвращается 0 или `buf` сохраняет ошибку

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufNodeDump(buf := input_buf; doc := input_doc; cur := input_cur; level := input_level; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2218) · [tree.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a4ac688324c4399).

- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L99908)

  Дамп buffer в `FILE`.

  **Результат:** количество записанных byte

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBufferDump(file := input_file; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buf.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L910) · [tree.h:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_569cdf7d61562147).

- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L99886)

  Выводит отладочную информацию для атрибута.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttr(output := input_output; attr := input_attr; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1314) · [debugXML.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62fe382e38060088).

- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L99894)

  Выводит отладочную информацию для списка атрибутов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttrList(output := input_output; attr := input_attr; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1352) · [debugXML.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1281cf3974d1b511).

- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L99961)

  Сбрасывает отладочную информацию для документа, она рекурсивная.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocument(output := input_output; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1454) · [debugXML.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5804733e2d982c49).

- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L99968)

  Сбрасывает отладочную информацию, касающуюся документа, не рекурсивно.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocumentHead(output := input_output; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1434) · [debugXML.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8499191bfa6a5041).

- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L100031)

  Сбрасывает отладочную информацию для узла элемента, это рекурсивно.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNode(output := input_output; node := input_node; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1392) · [debugXML.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ca8cca5ccff6143).

- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L100039)

  Сбрасывает отладочную информацию для списка узлов элемента, это рекурсивно

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNodeList(output := input_output; node := input_node; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1413) · [debugXML.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10fd7f3a7f3b55bb).

- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L100047)

  Сбрасывает отладочную информацию для узла элемента, она не является рекурсивной.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpOneNode(output := input_output; node := input_node; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1372) · [debugXML.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d326aa55083b7c46).

- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L99834)

  Стандартные процедуры дампа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpString(output := input_output; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [debugXML.c:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1285) · [debugXML.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9278adc48fe1e69e).

- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L99936)

  Сериализуйте документ XML в `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocDump(f := input_f; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2534) · [tree.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10457cc8f1ff0594).

- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L101899)

  Экономия.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemory(cur := input_cur; mem := input_mem; size := input_size; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2474) · [tree.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55568629a1123f38).

- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L101867)

  Сериализуйте документ XML в memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemoryEnc(out_doc := input_out_doc; doc_txt_ptr := input_doc_txt_ptr; doc_txt_len := input_doc_txt_len; txt_encoding := input_txt_encoding; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2406) · [tree.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b92e08624b4ddde3).

- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L101849)

  То же, что #xmlDocDumpFormatMemoryEnc, где для `encoding` установлено значение NULL, а для `format` установлено значение 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemory(cur := input_cur; mem := input_mem; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2461) · [tree.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_222a2d00e72756f3).

- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L101883)

  То же, что #xmlDocDumpFormatMemoryEnc с `format`, установленным на 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemoryEnc(out_doc := input_out_doc; doc_txt_ptr := input_doc_txt_ptr; doc_txt_len := input_doc_txt_len; txt_encoding := input_txt_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2488) · [tree.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b5c48b4fa67bf984).

- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L99991)

  Сериализуйте документ XML в `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDocFormatDump(f := input_f; cur := input_cur; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2504) · [tree.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa5faef366f0e075).

- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L100005)

  Сериализуйте узел XML в узел `FILE`.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlElemDump(f := input_f; doc := input_doc; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2275) · [tree.h:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1355)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a9268995096e8c44).

- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L106346)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemoryDump()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xmlmemory.c:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L338) · [xmlmemory.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d20656f54fc31940).

- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L100583)

  Сериализуйте узел XML в узел xmlBuffer.

  **Результат:** количество byte записанных в buffer или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeDump(buf := input_buf; doc := input_doc; cur := input_cur; level := input_level; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2175) · [tree.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1031107e374fdf2).

- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L103126)

  Сериализуйте узел XML в output buffer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNodeDumpOutput(buf := input_buf; doc := input_doc; cur := input_cur; level := input_level; format := input_format; encoding := input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2314) · [tree.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e0753e9d235098bf).

- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L108473)

  Закройте context сохранения документа, т. е. убедитесь, что весь буферизованный ввод обработан, и освободите структуру context.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveClose(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2045) · [xmlsave.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c841f1c4e5deccbd).

- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L104548)

  Сериализовать документ.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveDoc(ctxt := input_ctxt; doc := input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1946) · [xmlsave.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0860dfe99e9ce1f8).

- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L98225)

  То же, что #xmlSaveFormatFileEnc, где для `encoding` установлено значение NULL, а для `format` установлено значение 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFile(filename := input_filename; cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2667) · [tree.h:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1359)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e417947c678b84e7).

- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L98257)

  То же, что #xmlSaveFormatFileEnc с `format`, установленным на 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFileEnc(filename := input_filename; cur := input_cur; encoding := input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2641) · [tree.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1f7221852e4dbe1f).

- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L103106)

  То же, что #xmlSaveFormatFileTo с `format`, установленным на 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFileTo(buf := input_buf; cur := input_cur; encoding := input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2549) · [tree.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8fcfc7bcf1b268e).

- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L108461)

  Закройте context сохранения документа, т. е. убедитесь, что весь буферизованный ввод обработан, и освободите структуру context.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFinish(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2063) · [xmlsave.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cbd0f4e2ef75c21).

- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L108480)

  Очистите context сохранения документа, т. е. убедитесь, что весь буферизованный ввод был обработан.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFlush(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2030) · [xmlsave.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2b2ad0aba5e8f3dd).

- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L98241)

  То же, что #xmlSaveFormatFileEnc с `encoding`, установленным на NULL.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFile(filename := input_filename; cur := input_cur; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2654) · [tree.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1362)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bed783019d5354bf).

- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L98211)

  Сериализуйте документ XML в файл, используя заданную кодировку. Если `filename` равен `"-"`, используется стандартный вывод. Это потенциально небезопасно и может быть изменено в будущей версии.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileEnc(filename := input_filename; cur := input_cur; encoding := input_encoding; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2600) · [tree.h:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a8d941351233f38e).

- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L103090)

  Сериализуйте документ XML в output buffer.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileTo(buf := input_buf; cur := input_cur; encoding := input_encoding; format := input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2564) · [tree.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1e1acc8ab5f5dda).

- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L104526)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveSetAttrEscape(ctxt := input_ctxt; escape := input_escape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_415120cae7ab856c).

- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L104534)

  Установите пользовательскую function экранирования, которая будет использоваться для текста в содержимом элемента.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveSetEscape(ctxt := input_ctxt; escape := input_escape)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2091) · [xmlsave.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_93d699c67bc6b0e0).

- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L104514)

  Устанавливает string отступа.

  **Результат:** 0 в случае успеха, -1, если string NULL пуста или слишком длинна.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveSetIndentString(ctxt := input_ctxt; indent := input_indent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L116) · [xmlsave.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_180810aff79fbe27).

- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L100413)

  Создайте документ, сохраняющий context, сериализуемый в buffer с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveToBuffer(buffer := input_buffer; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1879) · [xmlsave.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8b07baa831618539).

- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L99266)

  Создайте документ, сохраняя context, сериализуя его в file descriptor с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveToFd(fd := input_fd; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1815) · [xmlsave.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52656886fb11136a).

- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L97793)

  Создайте документ, сохраняющий context, сериализующий имя файла с указанной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveToFilename(filename := input_filename; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1846) · [xmlsave.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a38d72ab1a75df72).

- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L99196)

  Создайте документ, сохраняющий context, сериализуемый в file descriptor с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveToIO(iowrite := input_iowrite; ioclose := input_ioclose; ioctx := input_ioctx; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1911) · [xmlsave.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37b5b089d6a2777c).

- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L104562)

  Сериализация поддерева начинается.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveTree(ctxt := input_ctxt; node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlsave.c:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1968) · [xmlsave.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_261239023c73e34b).

- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L109042)

  Сохраните URI как экранированную string.

  **Результат:** новая string (которая будет освобождена вызывающим абонентом)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSaveUri(uri := input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [uri.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1088) · [uri.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb287e5237da073a).

### Выходные буферы и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | Выходной XML-буфер, преобразователь кодировки и текст; escaping/func выбирает обработку специальных символов, compression — уровень сжатия файлового вывода. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L107039)

  Создайте буферизованный вывод синтаксического анализатора

  **Результат:** новый вывод parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAllocOutputBuffer(encoder := input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1358) · [xmlIO.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73b04a39def6ae26).

- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106591)

  Интерфейсы вывода

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupOutputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xmlIO.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2911) · [xmlIO.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4e97c1d4329d480).

- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L107738)

  очищает и закрывает выходной канал ввода-вывода и освобождает все связанные ресурсы

  **Результат:** количество записанных byte или отрицательный код xmlParserErrors в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferClose(out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1433) · [xmlIO.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db934eeb98f96844).

- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L100548)

  Создайте буферизованный вывод для постепенного сохранения в xmlBuffer.

  **Результат:** новый вывод parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateBuffer(buffer := input_buffer; encoder := input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1795) · [xmlIO.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f75335fb3259095).

- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L99294)

  Создайте буферизованный вывод для постепенного сохранения в file descriptor.

  **Результат:** новый вывод parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFd(fd := input_fd; encoder := input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2061) · [xmlIO.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fded63219b9b0f2c).

- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L99922)

  Создайте буферизованный вывод для постепенного сохранения в буферизованный ввод-вывод C `FILE *`.

  **Результат:** новый вывод parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFile(file := input_file; encoder := input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1767) · [xmlIO.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d854bcf78f18bcfe).

- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L98178)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilename(URI := input_URI; encoder := input_encoder; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34743bbdecfaf56c).

- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L97389)

  Регистрирует callback для обработки выходного файла URI.

  **Результат:** старое значение function регистрации

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilenameDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2189) · [xmlIO.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ea57ec8c5cc7171).

- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L99214)

  Создайте буферизованный вывод для постепенного сохранения в обработчике ввода-вывода.

  **Результат:** новый вывод parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateIO(iowrite := input_iowrite; ioclose := input_ioclose; ioctx := input_ioctx; encoder := input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2132) · [xmlIO.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ca4fc0a24c76870).

- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L107745)

  очищает выходной канал ввода-вывода

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferFlush(out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2640) · [xmlIO.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_13b82fdb17174b15).

- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L107727)

  Пара API для получения результатов, не копаясь в buffer

  **Результат:** pointer на данные или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetContent(out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1819) · [xmlIO.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36fa4478a7f839b4).

- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L107767)

  Возвращает длину данных, которые в данный момент хранятся в output buffer.

  **Результат:** 0 в случае ошибки или отсутствия данных, в противном случае — размер.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetSize(out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1836) · [xmlIO.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b0acfb2bbc0c99d1).

- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L103072)

  Запись содержимого array в выходной buffer ввода-вывода. Эта процедура обрабатывает перекодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWrite(out := input_out; len := input_len; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2382) · [xmlIO.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f6d0793594d4e3a).

- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L103040)

  Запись содержимого string в выходной buffer ввода-вывода. Эта процедура экранирует символы, а затем обрабатывает транскодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteEscape(out := input_out; str := input_str; escaping := input_escaping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2486) · [xmlIO.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d4fc24572133ff98).

- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L103055)

  Запись содержимого string в выходной buffer ввода-вывода. Эта процедура обрабатывает перекодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteString(out := input_out; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2560) · [xmlIO.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8817d99457424eef).

- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106490)

  Удалите верхние выходные callback из выходного stack. Это включает в себя скомпилированный ввод-вывод.

  **Результат:** номер зарегистрированного выходного callback или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPopOutputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xmlIO.c:2892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2892) · [xmlIO.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_597b58c48751e0e5).

- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106627)

  Регистрирует скомпилированные обработчики ввода-вывода по умолчанию.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultOutputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xmlIO.c:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2884) · [xmlIO.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c6005aa2e9838ad).

- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L99176)

  Зарегистрируйте новый набор callback ввода-вывода для обработки вывода.

  **Результат:** зарегистрированный номер обработчика или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterOutputCallbacks(matchFunc := input_matchFunc; openFunc := input_openFunc; writeFunc := input_writeFunc; closeFunc := input_closeFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2859) · [xmlIO.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d4f6ddc2648ac69f).

- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L97545)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefIndentTreeOutput(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L927) · [xmlsave.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0364f717beb39877).

- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L97400)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefOutputBufferCreateFilenameDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1133) · [xmlIO.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c482a96539f60f02).

- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L97578)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefSaveNoEmptyTags(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L962) · [xmlsave.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_618b0caaca492424).

- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L96579)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefTreeIndentString(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L945) · [xmlsave.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d5698732d6328ba6).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
