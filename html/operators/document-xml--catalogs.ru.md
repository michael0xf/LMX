# Каталоги и внешние ресурсы

Каталоги и внешние ресурсы — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.xml`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L104976) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-catalogs"></a>
## Каталоги и внешние ресурсы

XML Catalog сопоставляет публичные или системные идентификаторы с ресурсами. Сущности и XInclude используют внешние документы через выбранные загрузчики и правила разрешения имён.

### Записи и поиск в XML Catalog

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | Каталог и запись сопоставления: исходный идентификатор и заменяющий URI. Prefer/allow управляют выбором и разрешёнными источниками каталогов. |

- [`document.xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L108782)

  Добавьте запись в каталог, она может перезаписать существующие, но разные записи.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L108782):**

  ```lm2
  document.xml\libxml2\xmlACatalogAdd(input_catal input_type input_orig input_replace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3071)

  Источник: [catalog.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3058) · [catalog.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-89) · [LMX adapter: document.lm2:108771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89339c5fffdbdea8).

  <a id="reading-method-capi_89339c5fffdbdea8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L108698)

  Дамп данного каталога в данный файл.

  **Форма вызова [`xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L108698):**

  ```lm2
  document.xml\libxml2\xmlACatalogDump(input_catal input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3043)

  Источник: [catalog.c:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3034) · [catalog.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-117) · [LMX adapter: document.lm2:108690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108690)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a291925821a19bd7).

  <a id="reading-method-capi_a291925821a19bd7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L108751)

  Удалить запись из каталога

  **Результат:** количество удаленных записей в случае успеха, в противном случае -1

  **Форма вызова [`xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L108751):**

  ```lm2
  document.xml\libxml2\xmlACatalogRemove(input_catal input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3113)

  Источник: [catalog.c:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3103) · [catalog.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-95) · [LMX adapter: document.lm2:108742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2186d97afb4a6ad).

  <a id="reading-method-capi_d2186d97afb4a6ad"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L108766)

  Выполните полный поиск разрешения внешнего идентификатора.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L108766):**

  ```lm2
  document.xml\libxml2\xmlACatalogResolve(input_catal input_pubID input_sysID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2957)

  Источник: [catalog.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2945) · [catalog.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-99) · [LMX adapter: document.lm2:108756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6093bc361447d843).

  <a id="reading-method-capi_6093bc361447d843"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L108725)

  Попробуйте найти локальную ссылку каталога, связанную с общедоступным ID в этом каталоге.

  **Результат:** локальный ресурс, если он найден, или NULL в противном случае, возвращаемое значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L108725):**

  ```lm2
  document.xml\libxml2\xmlACatalogResolvePublic(input_catal input_pubID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2918)

  Источник: [catalog.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2907) · [catalog.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-108) · [LMX adapter: document.lm2:108716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108716)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ce7ddaa55eb2fcf).

  <a id="reading-method-capi_9ce7ddaa55eb2fcf"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L108738)

  Попробуйте найти ресурс каталога для системы ID.

  **Результат:** ресурс, если он найден, или NULL в противном случае, возвращаемое значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L108738):**

  ```lm2
  document.xml\libxml2\xmlACatalogResolveSystem(input_catal input_sysID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2880)

  Источник: [catalog.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2869) · [catalog.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-104) · [LMX adapter: document.lm2:108729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108729)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b22186e1071b20e7).

  <a id="reading-method-capi_b22186e1071b20e7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L108712)

  Выполните полный поиск разрешения URI.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L108712):**

  ```lm2
  document.xml\libxml2\xmlACatalogResolveURI(input_catal input_URI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3006)

  Источник: [catalog.c:2995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2995) · [catalog.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-112) · [LMX adapter: document.lm2:108703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108703)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ffaa5a3de6188426).

  <a id="reading-method-capi_ffaa5a3de6188426"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L115326)

  Добавьте запись в каталог, она может перезаписать существующие, но разные записи. Если вызывается перед любой другой процедурой каталогизации, позволяет переопределить общий каталог по умолчанию, установленный #xmlInitializeCatalog;

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L115326):**

  ```lm2
  document.xml\libxml2\xmlCatalogAdd(input_type input_orig input_replace)
  ```

  **Реализация C:** [catalog.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3503)

  Источник: [catalog.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3491) · [catalog.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-154) · [LMX adapter: document.lm2:115316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ee7074fe1f03c41).

  <a id="reading-method-capi_3ee7074fe1f03c41"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L106947)

  Добавить новую запись в список каталога

  **Результат:** обновленный список

  **Форма вызова [`xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L106947):**

  ```lm2
  document.xml\libxml2\xmlCatalogAddLocal(input_catalogs input_URL)
  ```

  **Реализация C:** [catalog.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3706)

  Источник: [catalog.c:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3698) · [catalog.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-175) · [LMX adapter: document.lm2:106938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106938)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0751473ea7883196).

  <a id="reading-method-capi_0751473ea7883196"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L114596)

  Освободите всю memory, связанную с каталогами.

  **Форма вызова [`xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L114596):**

  ```lm2
  document.xml\libxml2\xmlCatalogCleanup()
  ```

  **Реализация C:** [catalog.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3361)

  Источник: [catalog.c:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3357) · [catalog.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-137) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff09a2c23b6b00d8).

  <a id="reading-method-capi_ff09a2c23b6b00d8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L114306)

  Преобразуйте все записи каталога SGML в записи XML.

  **Результат:** количество записей, преобразованных в случае успеха, -1 в противном случае

  **Форма вызова [`xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L114306):**

  ```lm2
  document.xml\libxml2\xmlCatalogConvert()
  ```

  **Реализация C:** [catalog.c:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3557)

  Источник: [catalog.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3551) · [catalog.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-165) · [LMX adapter: document.lm2:114299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e6ec5a301f6defcf).

  <a id="reading-method-capi_e6ec5a301f6defcf"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L114892)

  Сохраните все содержимое глобального каталога в указанный файл.

  **Форма вызова [`xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L114892):**

  ```lm2
  document.xml\libxml2\xmlCatalogDump(input_out)
  ```

  **Реализация C:** [catalog.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3466)

  Источник: [catalog.c:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3460) · [catalog.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-140) · [LMX adapter: document.lm2:114887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fb9dcf17c60ded8).

  <a id="reading-method-capi_2fb9dcf17c60ded8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L114676)

  Дамп всего содержимого глобального каталога как xmlDoc. Эта function предназначена только для целей тестирования/отладки.

  **Результат:** Каталог как xmlDoc или NULL, в случае неудачи он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L114676):**

  ```lm2
  document.xml\libxml2\xmlCatalogDumpDoc()
  ```

  **Реализация C:** [catalog.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3483)

  Источник: [catalog.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3476) · [catalog.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-142) · [LMX adapter: document.lm2:114669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_446a23928b7a74e5).

  <a id="reading-method-capi_446a23928b7a74e5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L114696)

  Строго минимальные интерфейсы для каталогов отдельных документов, используемых анализатором.

  **Форма вызова [`xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L114696):**

  ```lm2
  document.xml\libxml2\xmlCatalogFreeLocal(input_catalogs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите memory, связанную со списком каталогов.

  </details>

  **Реализация C:** [catalog.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3689)

  Источник: [catalog.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3683) · [catalog.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-168) · [LMX adapter: document.lm2:114691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d27a69df2917383).

  <a id="reading-method-capi_6d27a69df2917383"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L114666)

  Используется для получения предпочтений пользователя относительно к каким каталогам следует принимать

  **Результат:** текущее значение xmlCatalogAllow

  **Форма вызова [`xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L114666):**

  ```lm2
  document.xml\libxml2\xmlCatalogGetDefaults()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте XML_PARSE_NO_SYS_CATALOG и XML_PARSE_CATALOG_PI.

  </details>

  **Реализация C:** [catalog.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3586)

  Источник: [catalog.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3576) · [catalog.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-195) · [LMX adapter: document.lm2:114659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114659)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2e2321241bf0809).

  <a id="reading-method-capi_b2e2321241bf0809"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L115160)

  Попробуйте найти ссылку на каталог, связанную с общедоступным ID.

  **Результат:** ресурс, если он найден, или NULL в противном случае.

  **Форма вызова [`xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L115160):**

  ```lm2
  document.xml\libxml2\xmlCatalogGetPublic(input_pubID)
  ```

  <a id="worked-capi_5984e74a3143a625"></a>
  **Пример на LMX · `xmlCatalogGetPublic`**

  Сохраним адрес, возвращённый `xmlCatalogGetPublic`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.xml\libxml2\XML_DEPRECATED_const_xmlChar document.xml\libxml2\xmlCatalogGetPublic(pubID)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCatalogResolvePublic

  </details>

  **Реализация C:** [catalog.c:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3863)

  Источник: [catalog.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3854) · [catalog.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-204) · [LMX adapter: document.lm2:115153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5984e74a3143a625).

  <a id="reading-method-capi_5984e74a3143a625"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L115289)

  устаревшие интерфейсы

  **Результат:** ресурс, если он найден, или NULL в противном случае.

  **Форма вызова [`xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L115289):**

  ```lm2
  document.xml\libxml2\xmlCatalogGetSystem(input_sysID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попробуйте найти ссылку на каталог, связанную с системой ID.

  устарело: используйте #xmlCatalogResolveSystem

  </details>

  **Реализация C:** [catalog.c:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3818)

  Источник: [catalog.c:3809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3809) · [catalog.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-198) · [LMX adapter: document.lm2:115282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b5903ca30ba19ea).

  <a id="reading-method-capi_9b5903ca30ba19ea"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L115724)

  Проверьте, каталог пуст

  **Результат:** 1, если каталог пуст, 0, если нет, amd -1 в случае ошибки.

  **Форма вызова [`xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L115724):**

  ```lm2
  document.xml\libxml2\xmlCatalogIsEmpty(input_catal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3170)

  Источник: [catalog.c:3161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3161) · [catalog.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-125) · [LMX adapter: document.lm2:115717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ae570e58ffe3839).

  <a id="reading-method-capi_7ae570e58ffe3839"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L107095)

  Выполните полный поиск разрешения внешнего идентификатора, используя список частного каталога документа.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L107095):**

  ```lm2
  document.xml\libxml2\xmlCatalogLocalResolve(input_catalogs input_pubID input_sysID)
  ```

  **Реализация C:** [catalog.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3744)

  Источник: [catalog.c:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3733) · [catalog.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-178) · [LMX adapter: document.lm2:107085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107085)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e91805d5395923f4).

  <a id="reading-method-capi_e91805d5395923f4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L106934)

  Выполните полный поиск разрешения URI, используя список частного каталога документа.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L106934):**

  ```lm2
  document.xml\libxml2\xmlCatalogLocalResolveURI(input_catalogs input_URI)
  ```

  **Реализация C:** [catalog.c:3784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3784)

  Источник: [catalog.c:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3774) · [catalog.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-182) · [LMX adapter: document.lm2:106925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_165c3fdaf22992d1).

  <a id="reading-method-capi_165c3fdaf22992d1"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L115379)

  Удалить запись из каталога

  **Результат:** количество удаленных записей в случае успеха, в противном случае -1

  **Форма вызова [`xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L115379):**

  ```lm2
  document.xml\libxml2\xmlCatalogRemove(input_value)
  ```

  **Реализация C:** [catalog.c:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3538)

  Источник: [catalog.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3531) · [catalog.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-158) · [LMX adapter: document.lm2:115372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1d399b087a8b1892).

  <a id="reading-method-capi_1d399b087a8b1892"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L115149)

  Выполните полный поиск разрешения внешнего идентификатора.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L115149):**

  ```lm2
  document.xml\libxml2\xmlCatalogResolve(input_pubID input_sysID)
  ```

  **Реализация C:** [catalog.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3431)

  Источник: [catalog.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3422) · [catalog.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-145) · [LMX adapter: document.lm2:115141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8dd20d3e65733f2d).

  <a id="reading-method-capi_8dd20d3e65733f2d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L115171)

  Попробуйте найти ссылку на каталог, связанную с общедоступным ID.

  **Результат:** ресурс, если он найден, или NULL в противном случае, возвращаемое значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L115171):**

  ```lm2
  document.xml\libxml2\xmlCatalogResolvePublic(input_pubID)
  ```

  **Реализация C:** [catalog.c:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3412)

  Источник: [catalog.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3404) · [catalog.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-150) · [LMX adapter: document.lm2:115164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_04695c0c4711e518).

  <a id="reading-method-capi_04695c0c4711e518"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L115300)

  Попробуйте найти ресурс каталога для системы ID.

  **Результат:** ресурс, если он найден, или NULL в противном случае, возвращаемое значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L115300):**

  ```lm2
  document.xml\libxml2\xmlCatalogResolveSystem(input_sysID)
  ```

  **Реализация C:** [catalog.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3394)

  Источник: [catalog.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3386) · [catalog.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-148) · [LMX adapter: document.lm2:115293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_938a52faaa1a5527).

  <a id="reading-method-capi_938a52faaa1a5527"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L114973)

  Выполните полный поиск разрешения URI.

  **Результат:** URI ресурса или NULL, если он не найден, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L114973):**

  ```lm2
  document.xml\libxml2\xmlCatalogResolveURI(input_URI)
  ```

  **Реализация C:** [catalog.c:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3449)

  Источник: [catalog.c:3441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3441) · [catalog.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-152) · [LMX adapter: document.lm2:114966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114966)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e61c7ccbb16b9419).

  <a id="reading-method-capi_e61c7ccbb16b9419"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L105681)

  Настройки предпочтений.

  **Результат:** предыдущее значение уровня отладки каталога

  **Форма вызова [`xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L105681):**

  ```lm2
  document.xml\libxml2\xmlCatalogSetDebug(input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется для установки уровня отладки для работы с каталогом, 0 отключает отладку, 1 включает ее.

  </details>

  **Реализация C:** [catalog.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3667)

  Источник: [catalog.c:3659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3659) · [catalog.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-184) · [LMX adapter: document.lm2:105674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105674)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fafced785fc0b10a).

  <a id="reading-method-capi_fafced785fc0b10a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L117910)

  Позволяет установить предпочтение между общедоступным и системным для удаления в разрешении каталога XML. Ср. раздел 4.1.1  спецификации. Допустимые значения: XML_CATA_PREFER_PUBLIC или XML_CATA_PREFER_SYSTEM.

  **Результат:** предыдущее значение настройки по умолчанию для делегирования

  **Форма вызова [`xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L117910):**

  ```lm2
  document.xml\libxml2\xmlCatalogSetDefaultPrefer(input_prefer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: этот параметр является глобальным и не является thread-safe.

  </details>

  **Реализация C:** [catalog.c:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3635)

  Источник: [catalog.c:3624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3624) · [catalog.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-191) · [LMX adapter: document.lm2:117902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117902)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f1fe395804babca).

  <a id="reading-method-capi_8f1fe395804babca"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117897)

  Используется для установки предпочтений пользователя относительно к каким каталогам следует принимать

  **Форма вызова [`xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117897):**

  ```lm2
  document.xml\libxml2\xmlCatalogSetDefaults(input_allow)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте XML_PARSE_NO_SYS_CATALOG и XML_PARSE_CATALOG_PI.

  </details>

  **Реализация C:** [catalog.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3600)

  Источник: [catalog.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3590) · [catalog.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-193) · [LMX adapter: document.lm2:117892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117892)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9f245c9379398ff8).

  <a id="reading-method-capi_9f245c9379398ff8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L115731)

  Преобразуйте все записи каталога SGML в записи XML.

  **Результат:** количество записей, преобразованных в случае успеха, -1 в противном случае

  **Форма вызова [`xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L115731):**

  ```lm2
  document.xml\libxml2\xmlConvertSGMLCatalog(input_catal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-849)

  Источник: [catalog.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-840) · [catalog.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-85) · [LMX adapter: document.lm2:115717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fbd45aa7d8e4695e).

  <a id="reading-method-capi_fbd45aa7d8e4695e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L116717)

  **Результат:** местные каталоги.

  **Форма вызова [`xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L116717):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetCatalogs(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3107)

  Источник: [parserInternals.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3100) · [parser.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1912) · [LMX adapter: document.lm2:116711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116711)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5920d2834aa6f6f4).

  <a id="reading-method-capi_5920d2834aa6f6f4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L111305)

  Установите локальные каталоги.

  **Форма вызова [`xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L111305):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetCatalogs(input_ctxt input_catalogs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3123)

  Источник: [parserInternals.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3114) · [parser.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1914) · [LMX adapter: document.lm2:111298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1affcae3b4b1add4).

  <a id="reading-method-capi_1affcae3b4b1add4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L115741)

  Освободить memory, выделенную для каталога

  **Форма вызова [`xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L115741):**

  ```lm2
  document.xml\libxml2\xmlFreeCatalog(input_catal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-486)

  Источник: [catalog.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-478) · [catalog.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-122) · [LMX adapter: document.lm2:115735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115735)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fde0302a428e77f).

  <a id="reading-method-capi_5fde0302a428e77f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L114626)

  Глобальные операции.

  **Форма вызова [`xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L114626):**

  ```lm2
  document.xml\libxml2\xmlInitializeCatalog()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузите системный каталог по умолчанию.

  </details>

  **Реализация C:** [catalog.c:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3221)

  Источник: [catalog.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3217) · [catalog.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-127) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_004e3a0f8c120c85).

  <a id="reading-method-capi_004e3a0f8c120c85"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L105485)

  Загрузите каталог и постройте связанные structure данных. Это может быть либо каталог XML, либо каталог SGML. Он будет повторяться в SGML CATALOG entries. С другой стороны, каталоги XML не обрабатываются рекурсивно.

  **Результат:** каталог разобран или NULL в случае ошибки

  **Форма вызова [`xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L105485):**

  ```lm2
  document.xml\libxml2\xmlLoadACatalog(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2768)

  Источник: [catalog.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2756) · [catalog.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-78) · [LMX adapter: document.lm2:105477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad1d31b887bd4559).

  <a id="reading-method-capi_ad1d31b887bd4559"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L105458)

  Загрузите каталог и сделайте его определения эффективными для loader внешних объектов по умолчанию. Это будет повторяться в SGML CATALOG entries. эта function не является thread-safe, инициализацию каталога желательно выполнять один раз при запуске

  **Результат:** 0 в случае успеха -1 в случае ошибки

  **Форма вызова [`xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L105458):**

  ```lm2
  document.xml\libxml2\xmlLoadCatalog(input_filename)
  ```

  **Реализация C:** [catalog.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3284)

  Источник: [catalog.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3274) · [catalog.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-133) · [LMX adapter: document.lm2:105449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105449)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79949bad6fcf4061).

  <a id="reading-method-capi_79949bad6fcf4061"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L105610)

  Загрузите каталоги и сделайте их определения эффективными для внешнего loader объектов по умолчанию. эта function не является thread-safe, инициализацию каталога желательно выполнять один раз при запуске

  **Форма вызова [`xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L105610):**

  ```lm2
  document.xml\libxml2\xmlLoadCatalogs(input_paths)
  ```

  **Реализация C:** [catalog.c:3320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3320)

  Источник: [catalog.c:3311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3311) · [catalog.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-135) · [LMX adapter: document.lm2:105604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_70a71a2cd5a64975).

  <a id="reading-method-capi_70a71a2cd5a64975"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L105493)

  Загрузите суперкаталог SGML. Он не будет расширять ссылки CATALOG или DELEGATE. Это необходимо только для управления суперкаталогами SGML, например для добавления и удаления записей CATALOG или DELEGATE.

  **Результат:** каталог разобран или NULL в случае ошибки

  **Форма вызова [`xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L105493):**

  ```lm2
  document.xml\libxml2\xmlLoadSGMLSuperCatalog(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2730)

  Источник: [catalog.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-2719) · [catalog.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-82) · [LMX adapter: document.lm2:105477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1d8f948e88831d2).

  <a id="reading-method-capi_a1d8f948e88831d2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L105702)

  Операции над заданным каталогом.

  **Результат:** xmlCatalog или NULL в случае ошибки.

  **Форма вызова [`xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L105702):**

  ```lm2
  document.xml\libxml2\xmlNewCatalog(input_sgml)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать новый каталог.

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3141)

  Источник: [catalog.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-3132) · [catalog.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-70) · [LMX adapter: document.lm2:105695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105695)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_097fa967d21168a9).

  <a id="reading-method-capi_097fa967d21168a9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L105504)

  проанализировать файл XML и построить дерево. Это похоже на #xmlParseFile, за исключением того, что он обходит все поиски по каталогу.

  **Результат:** результирующее дерево документа или NULL в случае ошибки

  **Форма вызова [`xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L105504):**

  ```lm2
  document.xml\libxml2\xmlParseCatalogFile(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: внутренняя function, не использовать

  </details>

  **Реализация C:** [catalog.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-944)

  Источник: [catalog.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=ru#line-933) · [catalog.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=ru#line-161) · [LMX adapter: document.lm2:105497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_843544dfd8c6ed4f).

  <a id="reading-method-capi_843544dfd8c6ed4f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Сущности и внешние объявления

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | Имя сущности, публичный/системный идентификатор и содержимое либо базовый URI для загрузки внешней сущности. |

- [`document.xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L109258)

  Добавьте новую сущность во внутреннее подмножество документа.

  **Результат:** pointer на сущность или NULL в случае ошибки

  **Форма вызова [`xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L109258):**

  ```lm2
  document.xml\libxml2\xmlAddDocEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #xmlAddEntity обеспечивает лучшую обработку ошибок.

  </details>

  **Реализация C:** [entities.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-370)

  Источник: [entities.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-356) · [entities.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-113) · [LMX adapter: document.lm2:109243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fbde31efbc5d0b9a).

  <a id="reading-method-capi_fbde31efbc5d0b9a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L109112)

  Зарегистрируйте новую сущность для этого документа.

  **Результат:** error code xmlParserErrors.

  **Форма вызова [`xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L109112):**

  ```lm2
  document.xml\libxml2\xmlAddEntity(input_doc input_extSubset input_name input_type input_publicId input_systemId input_content input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [entities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-186)

  Источник: [entities.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-170) · [entities.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-104) · [LMX adapter: document.lm2:109093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109093)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c57a4a4765df68f0).

  <a id="reading-method-capi_c57a4a4765df68f0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115977)

  Создайте копию таблицы сущностей.

  **Результат:** новый xmlEntitiesTable или NULL в случае ошибки.

  **Форма вызова [`xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115977):**

  ```lm2
  document.xml\libxml2\xmlCopyEntitiesTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [entities.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-665)

  Источник: [entities.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-656) · [entities.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-148) · [LMX adapter: document.lm2:115970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5e8043a2db11b06c).

  <a id="reading-method-capi_5e8043a2db11b06c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L114497)

  Создайте и инициализируйте пустую hash table объектов.

  **Результат:** только что созданный xmlEntitiesTable или NULL в случае ошибки.

  **Форма вызова [`xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L114497):**

  ```lm2
  document.xml\libxml2\xmlCreateEntitiesTable()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [entities.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-564)

  Источник: [entities.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-556) · [entities.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-145) · [LMX adapter: document.lm2:114490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c0e51e5b3092e85).

  <a id="reading-method-capi_6c0e51e5b3092e85"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114987)

  Создание context анализатора для внешнего объекта. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114987):**

  ```lm2
  document.xml\libxml2\xmlCreateEntityParserCtxt(input_URL input_ID input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:12408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12408)

  Источник: [parser.c:12395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12395) · [parserInternals.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-274) · [LMX adapter: document.lm2:114977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d44b45075a1ef2ea).

  <a id="reading-method-capi_d44b45075a1ef2ea"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L106757)

  Выводит отладочную информацию для всех объектов, используемых документом.

  **Форма вызова [`xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L106757):**

  ```lm2
  document.xml\libxml2\xmlDebugDumpEntities(input_output input_doc)
  ```

  **Реализация C:** [debugXML.c:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1341)

  Источник: [debugXML.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1334) · [debugXML.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-64) · [LMX adapter: document.lm2:106736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106736)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eee96d4ac2a97c89).

  <a id="reading-method-capi_eee96d4ac2a97c89"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L108601)

  При этом содержимое таблицы сущностей будет выгружено как определение XML DTD .

  **Форма вызова [`xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L108601):**

  ```lm2
  document.xml\libxml2\xmlDumpEntitiesTable(input_buf input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [entities.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-717)

  Источник: [entities.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-707) · [entities.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-155) · [LMX adapter: document.lm2:108593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e11269afd4d8ddad).

  <a id="reading-method-capi_e11269afd4d8ddad"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L108614)

  При этом содержимое таблицы сущностей будет выгружено как определение XML DTD .

  **Форма вызова [`xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L108614):**

  ```lm2
  document.xml\libxml2\xmlDumpEntityDecl(input_buf input_ent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [entities.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-681)

  Источник: [entities.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-671) · [entities.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-159) · [LMX adapter: document.lm2:108606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb79e9f89fdcace0).

  <a id="reading-method-capi_eb79e9f89fdcace0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L109165)

  Замените специальные символы предопределенными объектами или цифровыми ссылками на символы.

  **Результат:** вновь выделенная string с заменами.

  **Форма вызова [`xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L109165):**

  ```lm2
  document.xml\libxml2\xmlEncodeEntitiesReentrant(input_doc input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `doc` равен NULL или указывает на XML document, заменяет `<`, `>` и `&`
  предопределёнными entities. Carriage return заменяется на
  `
  `. Если `doc` или его encoding равны NULL, non-ASCII characters
  заменяются hexadecimal character reference.

  Если `doc` — HTML document, применяются правила HTML serialization.

  Без сообщения об ошибке удаляет некоторые недопустимые characters, например
  ASCII control codes.

  Альтернативный вариант — #xmlEncodeSpecialChars.

  </details>

  **Реализация C:** [entities.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-522)

  Источник: [entities.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-500) · [entities.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-138) · [LMX adapter: document.lm2:109156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3af3562d1b1ee7e3).

  <a id="reading-method-capi_3af3562d1b1ee7e3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115966)

  Освободите memory, используемую hash table объектов.

  **Форма вызова [`xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115966):**

  ```lm2
  document.xml\libxml2\xmlFreeEntitiesTable(input_table)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [entities.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-588)

  Источник: [entities.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-580) · [entities.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-151) · [LMX adapter: document.lm2:115960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115960)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c92929dd081cade6).

  <a id="reading-method-capi_c92929dd081cade6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L115987)

  Освобождает сущность.

  **Форма вызова [`xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L115987):**

  ```lm2
  document.xml\libxml2\xmlFreeEntity(input_entity)
  ```

  **Реализация C:** [entities.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-84)

  Источник: [entities.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-78) · [entities.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-102) · [LMX adapter: document.lm2:115982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115982)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d69dfdac84890da4).

  <a id="reading-method-capi_d69dfdac84890da4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L107786)

  Найдите общую сущность во внутреннем и внешнем подмножестве `doc`. Также проверяет наличие предопределенных объектов.

  **Результат:** pointer на сущность или NULL, если не найден.

  **Форма вызова [`xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L107786):**

  ```lm2
  document.xml\libxml2\xmlGetDocEntity(input_doc input_name)
  ```

  **Реализация C:** [entities.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-476)

  Источник: [entities.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-467) · [entities.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-129) · [LMX adapter: document.lm2:107777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107777)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_843d83d1883a3f67).

  <a id="reading-method-capi_843d83d1883a3f67"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L114686)

  Получите function разрешения внешних объектов по умолчанию для приложения.

  **Результат:** pointer function #xmlExternalEntityLoader

  **Форма вызова [`xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L114686):**

  ```lm2
  document.xml\libxml2\xmlGetExternalEntityLoader()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: см. #xmlSetExternalEntityLoader.

  </details>

  **Реализация C:** [parserInternals.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2628)

  Источник: [parserInternals.c:2620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2620) · [parser.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1677) · [LMX adapter: document.lm2:114679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114679)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f9a83d01ca80b58a).

  <a id="reading-method-capi_f9a83d01ca80b58a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109200)

  Найдите объект параметра во внутреннем и внешнем подмножестве `doc`.

  **Результат:** pointer на сущность или NULL, если не найден.

  **Форма вызова [`xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109200):**

  ```lm2
  document.xml\libxml2\xmlGetParameterEntity(input_doc input_name)
  ```

  **Реализация C:** [entities.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-428)

  Источник: [entities.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-419) · [entities.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-135) · [LMX adapter: document.lm2:109183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_796c59e50a6db516).

  <a id="reading-method-capi_796c59e50a6db516"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L115094)

  Найдите предопределенную сущность.

  **Результат:** сущность или NULL, если не найден.

  **Форма вызова [`xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L115094):**

  ```lm2
  document.xml\libxml2\xmlGetPredefinedEntity(input_name)
  ```

  <a id="worked-capi_60f6e7f179fb840f"></a>
  **Пример на LMX · `xmlGetPredefinedEntity`**

  Сохраним адрес, возвращённый `xmlGetPredefinedEntity`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.xml\libxml2\xmlEntity document.xml\libxml2\xmlGetPredefinedEntity(name)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [entities.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-306)

  Источник: [entities.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-299) · [entities.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-127) · [LMX adapter: document.lm2:115087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60f6e7f179fb840f).

  <a id="reading-method-capi_60f6e7f179fb840f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L105984)

  `URL` — имя файла или URL. Если if содержит подстроку "://", предполагается, что это устаревший расширенный IRI. В противном случае он рассматривается как путь к файловой системе.

  **Результат:** xmlParserInput или NULL

  **Форма вызова [`xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L105984):**

  ```lm2
  document.xml\libxml2\xmlLoadExternalEntity(input_URL input_ID input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `publicId` — это необязательный общедоступный XML ID, обычно из объявления типа документа. Используется для поиска по каталогу.

  Если поиск по каталогу включен (по умолчанию — «да») и URL или ID обнаружены в системных или локальных каталогах XML, URL заменяется результатом. Затем будут вызваны следующие loader ресурсов, если они были зарегистрированы (в порядке приоритета):

  - loader ресурсов установлен с #xmlCtxtSetResourceLoader
  - глобальный loader внешних объектов, установленный с помощью
  #xmlSetExternalEntityLoader (без разрешения каталога, устарело)
  - набор #xmlParserInputBufferCreateFilenameFunc для каждой нити с
  #xmlParserInputBufferCreateFilenameDefault (устарело)
  - loader по умолчанию, который вернет
  - результат соответствующего глобального входного callback, установленного с помощью
  #xmlRegisterInputCallbacks (устарело)
  - файл, открытый из файловой системы, с автоматическим обнаружением сжатых файлов, если встроена поддержка.

  </details>

  **Реализация C:** [parserInternals.c:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2743)

  Источник: [parserInternals.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2712) · [parser.h:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1679) · [LMX adapter: document.lm2:105973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105973)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55a646d247e9f701).

  <a id="reading-method-capi_55a646d247e9f701"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L109282)

  Создайте новую сущность.

  **Результат:** pointer на сущность или NULL в случае ошибки

  **Форма вызова [`xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L109282):**

  ```lm2
  document.xml\libxml2\xmlNewEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично #xmlAddDocEntity, но если `doc` — это NULL или для него не определено внутреннее подмножество, будет возвращен несвязанный объект. В этом случае вызывающая сторона несет ответственность за то, чтобы позже связать его с документом или освободить, когда он больше не понадобится.

  </details>

  **Реализация C:** [entities.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-396)

  Источник: [entities.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-379) · [entities.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-95) · [LMX adapter: document.lm2:109243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8288f2312938b35).

  <a id="reading-method-capi_b8288f2312938b35"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L111677)

  Создайте новый input stream на основе xmlEntity.

  **Результат:** новый input stream или NULL

  **Форма вызова [`xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L111677):**

  ```lm2
  document.xml\libxml2\xmlNewEntityInputStream(input_ctxt input_entity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2224)

  Источник: [parserInternals.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2214) · [parserInternals.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-302) · [LMX adapter: document.lm2:111668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111668)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25c2ec0b3d246763).

  <a id="reading-method-capi_25c2ec0b3d246763"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L105969)

  Определенный loader объектов, отключающий доступ к сети, но по-прежнему разрешающий доступ к локальному каталогу для разрешения.

  **Результат:** новый выделенный xmlParserInput или NULL.

  **Форма вызова [`xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L105969):**

  ```lm2
  document.xml\libxml2\xmlNoNetExternalEntityLoader(input_URL input_ID input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте XML_PARSE_NONET.

  </details>

  **Реализация C:** [parserInternals.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2582)

  Источник: [parserInternals.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2570) · [xmlIO.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-327) · [LMX adapter: document.lm2:105958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d8ca4d26d8c24f2).

  <a id="reading-method-capi_3d8ca4d26d8c24f2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L111436)

  Анализ внешнего общего объекта в существующем context анализа. Внешний общий анализируемый объект считается правильно сформированным, если он соответствует продукту, помеченному extParsedEnt.

  **Результат:** 0, если объект правильно сформирован, -1 в случае проблемы с аргументами и error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L111436):**

  ```lm2
  document.xml\libxml2\xmlParseCtxtExternalEntity(input_ctx input_URL input_ID input_lst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [78] extParsedEnt ::= TextDecl? содержание

  </details>

  **Реализация C:** [parser.c:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11920)

  Источник: [parser.c:11904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11904) · [parser.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1584) · [LMX adapter: document.lm2:111423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111423)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7005b4344002d76f).

  <a id="reading-method-capi_7005b4344002d76f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L105511)

  Разберите внешний объект XML вне context и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L105511):**

  ```lm2
  document.xml\libxml2\xmlParseEntity(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [78] extParsedEnt ::= TextDecl? содержание

  Это соответствует чанку "Well Balanced".

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:12390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12390)

  Источник: [parser.c:12373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12373) · [parser.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1520) · [LMX adapter: document.lm2:105497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fa7c4468f174e5e).

  <a id="reading-method-capi_2fa7c4468f174e5e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L116590)

  Разобрать объявление сущности. Всегда потребляет '<!'.

  **Форма вызова [`xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L116590):**

  ```lm2
  document.xml\libxml2\xmlParseEntityDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [70] EntityDecl ::= GEDecl | PEDecl

  [71] GEDecl ::= '<!ENTITY' S Name S EntityDef S? '>'

  [72] PEDecl ::= '<!ENTITY' S '%' S Name S PEDef S? '>'

  [73] EntityDef ::= EntityValue | (ExternalID NDataDecl?)

  [74] PEDef ::= EntityValue | ExternalID

  [76] NDataDecl ::= S 'NDATA' S Name

  [ VC: Объявленная нотация ] Имя должно соответствовать объявленному имени нотации.

  </details>

  **Реализация C:** [parser.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5447)

  Источник: [parser.c:5423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5423) · [parserInternals.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-377) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c2b4ead08016bf2).

  <a id="reading-method-capi_6c2b4ead08016bf2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L116826)

  **Результат:** xmlEntity, если он найден, или NULL в противном случае.

  **Форма вызова [`xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L116826):**

  ```lm2
  document.xml\libxml2\xmlParseEntityRef(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7530)

  Источник: [parser.c:7523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7523) · [parserInternals.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-425) · [LMX adapter: document.lm2:116820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd9a566aff0f77f6).

  <a id="reading-method-capi_fd9a566aff0f77f6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L111542)

  Анализ значения для объявлений ENTITY

  **Результат:** EntityValue, проанализированный с заменой ссылки или NULL

  **Форма вызова [`xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L111542):**

  ```lm2
  document.xml\libxml2\xmlParseEntityValue(input_ctxt input_orig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [9] EntityValue ::= '"' ([^%&"] | PEReference | Reference)* '"' |
  "'" ([^%&'] | PEReference | Ссылка)* "'"

  </details>

  **Реализация C:** [parser.c:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3647)

  Источник: [parser.c:3634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3634) · [parserInternals.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-343) · [LMX adapter: document.lm2:111533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25173f0af46ddca3).

  <a id="reading-method-capi_25173f0af46ddca3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L109800)

  Анализ внешнего общего объекта. Внешний общий анализируемый объект считается правильно сформированным, если он соответствует продукту с меткой extParsedEnt.

  **Результат:** 0, если объект правильно сформирован, -1 в случае проблемы с аргументами и error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L109800):**

  ```lm2
  document.xml\libxml2\xmlParseExternalEntity(input_doc input_sax input_user_data input_depth input_URL input_ID input_lst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарело: использовать #xmlParseCtxtExternalEntity.

  [78] extParsedEnt ::= TextDecl? содержание

  </details>

  **Реализация C:** [parser.c:11973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11973)

  Источник: [parser.c:11949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11949) · [parser.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1575) · [LMX adapter: document.lm2:109781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109781)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f385bdecab13f9a).

  <a id="reading-method-capi_2f385bdecab13f9a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107064)

  Определение сущности было проанализировано

  **Форма вызова [`xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107064):**

  ```lm2
  document.xml\libxml2\xmlSAX2EntityDecl(input_ctx input_name input_type input_publicId input_systemId input_content)
  ```

  **Реализация C:** [SAX2.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-520)

  Источник: [SAX2.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-509) · [SAX2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-66) · [LMX adapter: document.lm2:107050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107050)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f41acc9cb9c62fc).

  <a id="reading-method-capi_8f41acc9cb9c62fc"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L106971)

  Получить сущность по имени

  **Результат:** xmlEntity, если найден.

  **Форма вызова [`xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L106971):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetEntity(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-453)

  Источник: [SAX2.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-445) · [SAX2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-55) · [LMX adapter: document.lm2:106962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_57ec6985ef5a6228).

  <a id="reading-method-capi_57ec6985ef5a6228"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L106979)

  Получить объект parameter по имени

  **Результат:** xmlEntity, если найден.

  **Форма вызова [`xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L106979):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetParameterEntity(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-497)

  Источник: [SAX2.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-489) · [SAX2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-58) · [LMX adapter: document.lm2:106962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c9353fee3578c16).

  <a id="reading-method-capi_1c9353fee3578c16"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L107109)

  Это используется только для загрузки DTD. Предпочтительный способ установки пользовательских преобразователей — #xmlCtxtSetResourceLoader.

  **Результат:** вход parser.

  **Форма вызова [`xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L107109):**

  ```lm2
  document.xml\libxml2\xmlSAX2ResolveEntity(input_ctx input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-394)

  Источник: [SAX2.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-384) · [SAX2.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-61) · [LMX adapter: document.lm2:107099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_051e20c268cda768).

  <a id="reading-method-capi_051e20c268cda768"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107224)

  Что делать, если анализируется неразобранное объявление объекта

  **Форма вызова [`xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107224):**

  ```lm2
  document.xml\libxml2\xmlSAX2UnparsedEntityDecl(input_ctx input_name input_publicId input_systemId input_notationName)
  ```

  **Реализация C:** [SAX2.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-766)

  Источник: [SAX2.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-756) · [SAX2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-91) · [LMX adapter: document.lm2:107214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1b34fa161afb3f9).

  <a id="reading-method-capi_a1b34fa161afb3f9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L112195)

  Разберите внешний объект XML вне context и постройте дерево. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L112195):**

  ```lm2
  document.xml\libxml2\xmlSAXParseEntity(input_sax input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  [78] extParsedEnt ::= TextDecl? содержание

  Это соответствует чанку "Well Balanced".

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  </details>

  **Реализация C:** [parser.c:12341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12341)

  Источник: [parser.c:12321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12321) · [parser.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1516) · [LMX adapter: document.lm2:112185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_081fb6d8c61f1944).

  <a id="reading-method-capi_081fb6d8c61f1944"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117973)

  Обработка внешних сущностей фактически реализована в xmlIO.

  **Форма вызова [`xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117973):**

  ```lm2
  document.xml\libxml2\xmlSetExternalEntityLoader(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Изменяет function разрешения внешних объектов по умолчанию для приложения.

  устарел: это глобальный параметр, а не thread-safe. Использование
  #xmlCtxtSetResourceLoader или аналогичные function.

  </details>

  **Реализация C:** [parserInternals.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2616)

  Источник: [parserInternals.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2606) · [parser.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1670) · [LMX adapter: document.lm2:117968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2496e55456346fad).

  <a id="reading-method-capi_2496e55456346fad"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L111404)

  **Форма вызова [`xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L111404):**

  ```lm2
  document.xml\libxml2\xmlStringDecodeEntities(input_ctxt input_str input_what input_end input_end2 input_end3)
  ```

  **Реализация C:** [parser.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2823)

  Источник: [parserInternals.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-490) · [LMX adapter: document.lm2:111390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111390) · [parserInternals.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-493) · [LMX adapter: document.lm2:111390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_963e1e2115358ba5).

  <a id="reading-method-capi_963e1e2115358ba5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L111385)

  **Форма вызова [`xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L111385):**

  ```lm2
  document.xml\libxml2\xmlStringLenDecodeEntities(input_ctxt input_str input_len input_what input_end input_end2 input_end3)
  ```

  **Реализация C:** [parser.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2797)

  Источник: [parserInternals.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-501) · [LMX adapter: document.lm2:111370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1ff2af3a272d8f4).

  <a id="reading-method-capi_a1ff2af3a272d8f4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L105812)

  Установите и верните предыдущее значение для поддержки сущностей по умолчанию.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова [`xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L105812):**

  ```lm2
  document.xml\libxml2\xmlSubstituteEntitiesDefault(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте современные параметры API с XML_PARSE_NOENT.

  </details>

  **Реализация C:** [parserInternals.c:3714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3714)

  Источник: [parserInternals.c:3704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3704) · [parser.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1415) · [LMX adapter: document.lm2:105793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0000c583b0508da9).

  <a id="reading-method-capi_0000c583b0508da9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105778)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105778):**

  ```lm2
  document.xml\libxml2\xmlThrDefSubstituteEntitiesDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_NOENT.

  </details>

  **Реализация C:** [globals.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1052)

  Источник: [globals.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1044) · [parser.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1429) · [LMX adapter: document.lm2:105717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f7145269d39e963).

  <a id="reading-method-capi_2f7145269d39e963"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### XInclude и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | Документ/поддерево для XInclude, флаги обработки и загрузчик с пользовательскими данными. Loader возвращает вход внешнего документа. |

- [`document.xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L114418)

  Подпрограмму обнаружения по умолчанию можно переопределить, они вызывают callback обнаружения по умолчанию.

  **Результат:** текущая function или NULL;

  **Форма вызова [`xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L114418):**

  ```lm2
  document.xml\libxml2\xlinkGetDefaultDetect()
  ```

  <a id="worked-capi_2276a243e749ca88"></a>
  **Пример на LMX · `xlinkGetDefaultDetect`**

  Соберём входные данные для `xlinkGetDefaultDetect` в одном описании метода.

  ```lm2
  ReadXlinkGetDefaultDetect:
      return: document.xml\libxml2\XML_DEPRECATED_xlinkNodeDetectFunc
      run:
          return: document.xml\libxml2\xlinkGetDefaultDetect()
  ```

  При вызове `run` получим значение типа `XML_DEPRECATED_xlinkNodeDetectFunc`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите стандартную процедуру обнаружения xlink

  устарело: не использовать.

  </details>

  **Реализация C:** [xlink.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-69)

  Источник: [xlink.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-61) · [xlink.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=ru#line-161) · [LMX adapter: document.lm2:114411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2276a243e749ca88).

  <a id="reading-method-capi_2276a243e749ca88"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L114477)

  Подпрограммы для установки/получения обработчиков по умолчанию.

  **Результат:** текущее значение xlinkHandler.

  **Форма вызова [`xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L114477):**

  ```lm2
  document.xml\libxml2\xlinkGetDefaultHandler()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите обработчик xlink по умолчанию.

  устарело: не использовать.

  </details>

  **Реализация C:** [xlink.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-44)

  Источник: [xlink.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-36) · [xlink.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=ru#line-173) · [LMX adapter: document.lm2:114470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f13928b393602cf7).

  <a id="reading-method-capi_f13928b393602cf7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L109501)

  Сам модуль обнаружения ссылок.

  **Результат:** xlinkType узла (XLINK_TYPE_NONE, если ссылка не обнаружена.

  **Форма вызова [`xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L109501):**

  ```lm2
  document.xml\libxml2\xlinkIsLink(input_doc input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, несет ли данный узел атрибуты, необходимые для того, чтобы быть элементом связи (или является одним из элементов связи, выданных из (X)HTML DtDs).
  Эта процедура не пытается выполнить полную проверку действительности ссылки, а пытается обнаружить и вернуть соответствующий type ссылки.

  устарел: код XLink так и не был завершен.

  </details>

  **Реализация C:** [xlink.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-107)

  Источник: [xlink.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-92) · [xlink.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=ru#line-183) · [LMX adapter: document.lm2:109492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109492)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6fb82afcdc6cd20c).

  <a id="reading-method-capi_6fb82afcdc6cd20c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L117876)

  Установите процедуру обнаружения xlink по умолчанию

  **Форма вызова [`xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L117876):**

  ```lm2
  document.xml\libxml2\xlinkSetDefaultDetect(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [xlink.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-81)

  Источник: [xlink.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-73) · [xlink.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=ru#line-171) · [LMX adapter: document.lm2:117870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_474f7490d29d38f2).

  <a id="reading-method-capi_474f7490d29d38f2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L115562)

  Установите обработчики xlink по умолчанию

  **Форма вызова [`xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L115562):**

  ```lm2
  document.xml\libxml2\xlinkSetDefaultHandler(input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [xlink.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-57)

  Источник: [xlink.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=ru#line-49) · [xlink.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=ru#line-181) · [LMX adapter: document.lm2:115556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36d9fc72e660c58d).

  <a id="reading-method-capi_36d9fc72e660c58d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L107773)

  **Форма вызова [`xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L107773):**

  ```lm2
  document.xml\libxml2\xmlEncodeSpecialChars(input_doc input_input)
  ```

  **Реализация C:** [entities.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=ru#line-548)

  Источник: [entities.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=ru#line-141) · [LMX adapter: document.lm2:107766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33d3379b2bfc2fb2).

  <a id="reading-method-capi_33d3379b2bfc2fb2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L117789)

  Освободите context XInclude

  **Форма вызова [`xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L117789):**

  ```lm2
  document.xml\libxml2\xmlXIncludeFreeContext(input_ctxt)
  ```

  **Реализация C:** [xinclude.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-281)

  Источник: [xinclude.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-275) · [xinclude.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-112) · [LMX adapter: document.lm2:117784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117784)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7afb7be9afdb3b06).

  <a id="reading-method-capi_7afb7be9afdb3b06"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117780)

  **Результат:** последний error code.

  **Форма вызова [`xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117780):**

  ```lm2
  document.xml\libxml2\xmlXIncludeGetLastError(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xinclude.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-1978)

  Источник: [xinclude.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-1971) · [xinclude.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-110) · [LMX adapter: document.lm2:117774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64ba0307348ee735).

  <a id="reading-method-capi_64ba0307348ee735"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L115889)

  контекстная обработка

  **Результат:** новый набор

  **Форма вызова [`xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L115889):**

  ```lm2
  document.xml\libxml2\xmlXIncludeNewContext(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает новый context XInclude.

  </details>

  **Реализация C:** [xinclude.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-258)

  Источник: [xinclude.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-251) · [xinclude.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-93) · [LMX adapter: document.lm2:115882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115882)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b1f76d10f91fca44).

  <a id="reading-method-capi_b1f76d10f91fca44"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L115856)

  автономная обработка

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L115856):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcess(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте замену XInclude в документе XML `doc`.

  </details>

  **Реализация C:** [xinclude.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2126)

  Источник: [xinclude.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2118) · [xinclude.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-72) · [LMX adapter: document.lm2:115849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115849)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fe3a5f8bf493eb1d).

  <a id="reading-method-capi_fe3a5f8bf493eb1d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L109047)

  Реализуйте замену XInclude в документе XML `doc`.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L109047):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessFlags(input_doc input_flags)
  ```

  **Реализация C:** [xinclude.c:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2114)

  Источник: [xinclude.c:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2105) · [xinclude.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-78) · [LMX adapter: document.lm2:109038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54f835528add937a).

  <a id="reading-method-capi_54f835528add937a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L109088)

  Реализуйте замену XInclude в документе XML `doc`.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L109088):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessFlagsData(input_doc input_flags input_data)
  ```

  **Реализация C:** [xinclude.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2094)

  Источник: [xinclude.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2083) · [xinclude.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-81) · [LMX adapter: document.lm2:109076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_804314a11c15a16a).

  <a id="reading-method-capi_804314a11c15a16a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L114015)

  Реализуйте замену XInclude для данного поддерева, повторно используя информацию и данные, поступающие из данного context.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L114015):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessNode(input_ctxt input_tree)
  ```

  **Реализация C:** [xinclude.c:2180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2180)

  Источник: [xinclude.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2170) · [xinclude.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-114) · [LMX adapter: document.lm2:114005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114005)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ca24df80b2efd99).

  <a id="reading-method-capi_0ca24df80b2efd99"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L116367)

  Реализуйте замену XInclude для данного поддерева.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L116367):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessTree(input_tree)
  ```

  **Реализация C:** [xinclude.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2166)

  Источник: [xinclude.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2158) · [xinclude.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-89) · [LMX adapter: document.lm2:116360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_09be2b1e7c486444).

  <a id="reading-method-capi_09be2b1e7c486444"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L110577)

  Реализуйте замену XInclude для данного поддерева.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L110577):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessTreeFlags(input_tree input_flags)
  ```

  **Реализация C:** [xinclude.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2139)

  Источник: [xinclude.c:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2130) · [xinclude.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-91) · [LMX adapter: document.lm2:110568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110568)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb00ba9e08a6f1dd).

  <a id="reading-method-capi_bb00ba9e08a6f1dd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L110594)

  Реализуйте замену XInclude на узле XML `tree`.

  **Результат:** 0, если замена не была произведена, -1, если какая-то обработка завершилась неудачно или количество выполненных замен.

  **Форма вызова [`xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L110594):**

  ```lm2
  document.xml\libxml2\xmlXIncludeProcessTreeFlagsData(input_tree input_flags input_data)
  ```

  **Реализация C:** [xinclude.c:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2062)

  Источник: [xinclude.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2050) · [xinclude.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-85) · [LMX adapter: document.lm2:110582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3cde7367f71fb5ab).

  <a id="reading-method-capi_3cde7367f71fb5ab"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114044)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях. Если обработчик — NULL, обработчик ошибок будет деактивирован.

  **Форма вызова [`xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114044):**

  ```lm2
  document.xml\libxml2\xmlXIncludeSetErrorHandler(input_ctxt input_handler input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xinclude.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-1994)

  Источник: [xinclude.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-1984) · [xinclude.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-102) · [LMX adapter: document.lm2:114034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25211cfa64b2d51d).

  <a id="reading-method-capi_25211cfa64b2d51d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L114000)

  Установите flag, используемые для дальнейшей обработки ресурсов XML.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L114000):**

  ```lm2
  document.xml\libxml2\xmlXIncludeSetFlags(input_ctxt input_flags)
  ```

  **Реализация C:** [xinclude.c:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2028)

  Источник: [xinclude.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2020) · [xinclude.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-99) · [LMX adapter: document.lm2:113991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad6a8e4b00b6af49).

  <a id="reading-method-capi_ad6a8e4b00b6af49"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114029)

  Зарегистрируйте callback, которая будет вызываться для загрузки включенных документов.

  **Форма вызова [`xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114029):**

  ```lm2
  document.xml\libxml2\xmlXIncludeSetResourceLoader(input_ctxt input_loader input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [xinclude.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2012)

  Источник: [xinclude.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=ru#line-2002) · [xinclude.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=ru#line-106) · [LMX adapter: document.lm2:114020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_90b0d45d45b785d7).

  <a id="reading-method-capi_90b0d45d45b785d7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
