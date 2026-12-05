# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

- `document\xml\xmlStrEqual`
- `document\xml\xmlStrPrintf`
- `document\xml\xmlStrQEqual`
- `document\xml\xmlStrVPrintf`
- `document\xml\xmlStrcasecmp`
- `document\xml\xmlStrcasestr`
- `document\xml\xmlStrcat`
- `document\xml\xmlStrchr`
- `document\xml\xmlStrcmp`
- `document\xml\xmlStrdup`
- `document\xml\xmlStringGetNodeList`
- `document\xml\xmlStringLenGetNodeList`
- `document\xml\xmlStrlen`
- `document\xml\xmlStrncasecmp`
- `document\xml\xmlStrncat`
- `document\xml\xmlStrncatNew`
- `document\xml\xmlStrncmp`
- `document\xml\xmlStrndup`
- `document\xml\xmlStrstr`
- `document\xml\xmlStrsub`
- `document\xml\xmlUTF8Charcmp`
- `document\xml\xmlUTF8Size`
- `document\xml\xmlUTF8Strlen`
- `document\xml\xmlUTF8Strloc`
- `document\xml\xmlUTF8Strndup`
- `document\xml\xmlUTF8Strpos`
- `document\xml\xmlUTF8Strsize`
- `document\xml\xmlUTF8Strsub`
- `document\xml\xmlUTF8ToIsolat1`

<a id="example-capi_de52a96810e94fae"></a>
#### Пример: `document\xml\xmlStrlen`

Подсчёт байтов NUL-терминированной строки café в UTF-8: 63 61 66 C3 A9.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_libxml2\capi_de52a96810e94fae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_str` | Доступный для чтения массив `xmlChar` с байтами `0x63,0x61,0x66,0xc3,0xa9,0x00`. |

Условия примера:

- Вход заимствуется и остаётся неизменным. Этот API считает байты, а не скалярные значения Unicode.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L61)

### Кодировки и преобразование

- `document\xml\xmlAddEncodingAlias`
- `document\xml\xmlCharEncCloseFunc`
- `document\xml\xmlCharEncFirstLine`
- `document\xml\xmlCharEncInFunc`
- `document\xml\xmlCharEncNewCustomHandler`
- `document\xml\xmlCharEncOutFunc`
- `document\xml\xmlCheckUTF8`
- `document\xml\xmlCleanupCharEncodingHandlers`
- `document\xml\xmlCleanupEncodingAliases`
- `document\xml\xmlCreateCharEncodingHandler`
- `document\xml\xmlDelEncodingAlias`
- `document\xml\xmlDetectCharEncoding`
- `document\xml\xmlFindCharEncodingHandler`
- `document\xml\xmlGetCharEncodingHandler`
- `document\xml\xmlGetCharEncodingName`
- `document\xml\xmlGetEncodingAlias`
- `document\xml\xmlGetUTF8Char`
- `document\xml\xmlInitCharEncodingHandlers`
- `document\xml\xmlIsolat1ToUTF8`
- `document\xml\xmlLookupCharEncodingHandler`
- `document\xml\xmlNewCharEncodingHandler`
- `document\xml\xmlOpenCharEncodingHandler`
- `document\xml\xmlRegisterCharEncodingHandler`

### URI и представление текста

- `document\xml\apr_text_append` — Добавить фрагмент текста в конец списка.
- `document\xml\apr_xml_insert_uri`
- `document\xml\apr_xml_quote_elem` — Экранировать элемент XML.
- `document\xml\apr_xml_quote_string` — Экранировать строку XML: заменить «<», «>» и «&» на &lt;, &gt; и &amp;.
- `document\xml\apr_xml_to_text` — Преобразовать дерево элементов XML в плоский текст.
- `document\xml\xmlBuildRelativeURI`
- `document\xml\xmlBuildRelativeURISafe`
- `document\xml\xmlBuildURI`
- `document\xml\xmlBuildURISafe`
- `document\xml\xmlCanonicPath`
- `document\xml\xmlCharStrdup`
- `document\xml\xmlCharStrndup`
- `document\xml\xmlCreateURI`
- `document\xml\xmlFreeURI`
- `document\xml\xmlNormalizeURIPath`
- `document\xml\xmlPathToURI`
- `document\xml\xmlPrintURI`
- `document\xml\xmlURIEscape`
- `document\xml\xmlURIEscapeStr`
- `document\xml\xmlURIUnescapeString`

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
