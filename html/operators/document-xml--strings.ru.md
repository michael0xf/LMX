# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L118823) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | Строки xmlChar/UTF-8, добавляемый текст и предел длины. UTF8-варианты выбирают кодовые точки; обычные байтовые варианты считают байты. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L139418)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/document.lm2#L139419)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L139420)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L139421)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L139422)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L139423)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L139424)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L139425)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L139426)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L139427)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L139435)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L139437)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L139438)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L139439)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L139440)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L139441)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L139442)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L139443)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L139444)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L139445)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L139620)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L139621)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L139622)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L139623)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L139624)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L139625)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L139626)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L139627)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L139628)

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

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138635)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L138722)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L138723)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L138724)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L138725)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L138726)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L138734)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L138737)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L138738)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138766)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138843)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L138845)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138884)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138922)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L138923)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138933)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L138949)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L138988)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L139012)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139048)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139091)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139168)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139320)

### URI и представление текста

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | URI/путь и базовый URI для разрешения ссылки либо текст для представления с кавычками. Pbuf/psize получают сформированную строку и её размер. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L138616) — Добавить фрагмент текста в конец списка.
- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L139679)
- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L139686) — Экранировать элемент XML.
- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L139687) — Экранировать строку XML: заменить «<», «>» и «&» на &lt;, &gt; и &amp;.
- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L139688) — Преобразовать дерево элементов XML в плоский текст.
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L138691)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L138692)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L138693)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L138694)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L138700)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L138728)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L138729)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L138776)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L138917)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L139166)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L139269)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L139283)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L139617)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L139618)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L139619)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
