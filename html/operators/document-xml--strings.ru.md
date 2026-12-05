# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107081) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | Строки xmlChar/UTF-8, добавляемый текст и предел длины. UTF8-варианты выбирают кодовые точки; обычные байтовые варианты считают байты. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L115303)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/document.lm2#L108135)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L114745)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L108336)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L115308)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L115357)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L112919)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110548)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L115313)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L112903)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L113430)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L109064)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L115287)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109221)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L108972)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109226)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109231)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L107665)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L115362)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L107994)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L115642)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L115626)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L115631)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L115664)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L107904)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L107920)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L107909)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L108006)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L114551)

<a id="example-capi_de52a96810e94fae"></a>
#### Пример: `document\xml\xmlStrlen`

Подсчёт байтов NUL-терминированной строки café в UTF-8: 63 61 66 C3 A9.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\xml\libxml2\prepared\xmlStrlen(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_str` | Доступный для чтения массив `xmlChar` с байтами `0x63,0x61,0x66,0xc3,0xa9,0x00`. |

Условия примера:

- Вход заимствуется и остаётся неизменным. Этот API считает байты, а не скалярные значения Unicode.

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L62)

### Кодировки и преобразование

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Вход/выход преобразования кодировки с доступными длинами; inlen/outlen после вызова сообщают использованный/записанный объём. Handler и его контексты сохраняют состояние конвертера. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L114257)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L113810)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L113827)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L113832)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108495)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L113837)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L115621)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116117)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116119)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108732)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L111076)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L107780)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114236)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L110893)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L110898)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L111081)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L115653)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116137)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L114546)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107507)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108520)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108073)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L113815)

### URI и представление текста

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | URI/путь и базовый URI для разрешения ссылки либо текст для представления с кавычками. Pbuf/psize получают сформированную строку и её размер. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L107175) — Добавить фрагмент текста в конец списка.
- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107219)
- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107163) — Экранировать элемент XML.
- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107089) — Экранировать строку XML: заменить «<», «>» и «&» на &lt;, &gt; и &amp;.
- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107106) — Преобразовать дерево элементов XML в плоский текст.
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L110970)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110987)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L110975)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110992)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L114703)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L112798)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L107660)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L110692)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L115595)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L114713)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L114723)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L115410)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L115292)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L115335)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108097)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
