# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xpath`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L124639) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Компиляция и вычисление XPath](#purpose-expressions)
- [Наборы узлов и обход](#purpose-nodes)
- [Значения, преобразования и функции](#purpose-values)
- [Контексты, пространства имён и переменные](#purpose-context)

<a id="purpose-expressions"></a>
## Компиляция и вычисление XPath

XPath вычисляется относительно контекста документа и текущего узла. Выражение можно выполнить сразу либо скомпилировать для повторного использования; результат имеет собственный тип и время жизни.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `comp`, `res`, `node` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L125728)

  Отдельные точки входа для компиляции/оценки.

  **Результат:** xmlXPathCompExpr, полученный в результате компиляции, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L125728):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompile(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скомпилируйте выражение XPath

  </details>

  **Реализация C:** [xpath.c:11906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11906)

  Источник: [xpath.c:11898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11898) · [xpath.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:125721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125721)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdde3f736adcc364).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L124966)

  Оцените предварительно скомпилированное выражение XPath в данном context.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L124966):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEval(input_comp input_ctx)
  ```

  **Реализация C:** [xpath.c:11969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11969)

  Источник: [xpath.c:11960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11960) · [xpath.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:124957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124957)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9a911a2a16af39d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124979)

  Применяет function XPath boolean() к результату данного скомпилированного выражения.

  **Результат:** 1, если выражение имеет значение true, 0, если оно имеет значение false, и -1 в случае API и внутренних ошибок.

  **Форма вызова [`xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124979):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEvalToBoolean(input_comp input_ctxt)
  ```

  **Реализация C:** [xpath.c:11987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11987)

  Источник: [xpath.c:11977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11977) · [xpath.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:124970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6beadce387b8b16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L125052)

  Скомпилируйте выражение XPath

  **Результат:** xmlXPathCompExpr, полученный в результате компиляции, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L125052):**

  ```lm2
  document\xpath\libxml2\xmlXPathCtxtCompile(input_ctxt input_str)
  ```

  **Реализация C:** [xpath.c:11822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11822)

  Источник: [xpath.c:11813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11813) · [xpath.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:125043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1cde4a4f540369a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L124783)

  Оцените путь к местоположению XPath в данном context.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L124783):**

  ```lm2
  document\xpath\libxml2\xmlXPathEval(input_str input_ctx)
  ```

  **Реализация C:** [xpath.c:12060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12060)

  Источник: [xpath.c:12051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12051) · [xpath.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:124774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05f04405e4ef547e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126183)

  Разберите и оцените выражение XPath в заданном context, а затем поместите результат в stack context.

  **Форма вызова [`xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126183):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpr(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xpath.c:12002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12002)

  Источник: [xpath.c:11993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11993) · [xpathInternals.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:126177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ccce85227b0a0dff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L124796)

  Псевдоним #xmlXPathEval.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L124796):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpression(input_str input_ctxt)
  ```

  **Реализация C:** [xpath.c:12137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12137)

  Источник: [xpath.c:12128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12128) · [xpath.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:124787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f18f8f8f1b24992a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L125183)

  Оцените результат предиката для текущего узла. PredicateExpr оценивается путем вычисления выражения Expr и преобразования результата в boolean значение. Если результатом является число, результат будет преобразован в true, если число равно положению узла context в списке узлов context (как возвращается function позиции), и будет преобразован в false в противном случае; если результат не является числом, то результат будет преобразован, как при вызове boolean function.

  **Результат:** 1, если предикат истинен, 0 в противном случае.

  **Форма вызова [`xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L125183):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalPredicate(input_ctxt input_res)
  ```

  **Реализация C:** [xpath.c:11589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11589)

  Источник: [xpath.c:11574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11574) · [xpath.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:125171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_877716a89a8a41e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L125647)

  Оцените результат предиката для текущего узла. PredicateExpr оценивается путем вычисления выражения Expr и преобразования результата в boolean значение. Если результатом является число, результат будет преобразован в true, если число равно положению узла context в списке узлов context (как возвращается function позиции), и будет преобразован в false в противном случае; если результат не является числом, то результат будет преобразован, как при вызове boolean function.

  **Результат:** 1, если предикат истинен, 0 в противном случае.

  **Форма вызова [`xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L125647):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvaluatePredicateResult(input_ctxt input_res)
  ```

  **Реализация C:** [xpath.c:11625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11625)

  Источник: [xpath.c:11610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-11610) · [xpathInternals.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:125635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125635)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ce46a79b1678cd8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126298)

  Освободите xmlXPathParserContext

  **Форма вызова [`xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126298):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeParserContext(input_ctxt)
  ```

  **Реализация C:** [xpath.c:4879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4879)

  Источник: [xpath.c:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4873) · [xpathInternals.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6ffa4c6534c95f1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L124809)

  Утилиты для расширения XPath.

  **Результат:** только что выделенный xmlXPathParserContext.

  **Форма вызова [`xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L124809):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewParserContext(input_str input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый xmlXPathParserContext.

  </details>

  **Реализация C:** [xpath.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4807)

  Источник: [xpath.c:4799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4799) · [xpathInternals.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:124800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124800)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25e3ec6c863ae240).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L124938)

  Оцените путь к местоположению XPath в данном context. Узел 'node' установлен как узел context. Узел context не восстанавливается.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL.
  вызывающий абонент должен освободить object.

  **Форма вызова [`xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L124938):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeEval(input_node input_str input_ctx)
  ```

  **Реализация C:** [xpath.c:12120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12120)

  Источник: [xpath.c:12109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12109) · [xpath.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-530) · [Адаптер LMX: document.lm2:124926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06f4053e27efa3fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126241)

  Разберите неколонизированное имя XML.

  **Результат:** имя NC или NULL

  **Форма вызова [`xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126241):**

  ```lm2
  document\xpath\libxml2\xmlXPathParseNCName(input_ctxt)
  ```

  **Реализация C:** [xpath.c:8147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8147)

  Источник: [xpath.c:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8139) · [xpathInternals.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:126234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e63b02e20dce665).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126248)

  проанализировать имя XML

  **Результат:** имя или NULL

  **Форма вызова [`xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126248):**

  ```lm2
  document\xpath\libxml2\xmlXPathParseName(input_ctxt)
  ```

  **Реализация C:** [xpath.c:8199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8199)

  Источник: [xpath.c:8191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8191) · [xpathInternals.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:126234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d8ec8d917df5d928).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L125717)

  Существующие function.

  **Результат:** значение double.

  **Форма вызова [`xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L125717):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringEvalNumber(input_str)
  ```

  <a id="worked-capi_e6d7391c12d93fb8"></a>
  **Пример на LMX · `xmlXPathStringEvalNumber`**

  Измерим отклонение результата `xmlXPathStringEvalNumber` от опорного значения `reference`.

  ```lm2
  double: observed := document\xpath\libxml2\xmlXPathStringEvalNumber(str)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [30a] Float ::= Число ('e' Цифры?)?

  [30] Число ::= Цифры ('.' Цифры?)?
  | '.' Цифры [31] Цифры ::= [0-9]+

  Компиляция числа в string В дополнение к выражению числа эта function также обрабатывает отрицательные значения: '-' Число.

  </details>

  **Реализация C:** [xpath.c:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8236)

  Источник: [xpath.c:8221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8221) · [xpathInternals.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:125710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e6d7391c12d93fb8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | Набор узлов, отдельный узел или два набора для сравнения/объединения. Namespace-узлы сохраняют связь с тем элементом, которому они принадлежат. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125975)

  Преобразует набор узлов в его boolean значение

  **Результат:** boolean значение

  **Форма вызова [`xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125975):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToBoolean(input_ns)
  ```

  **Реализация C:** [xpath.c:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4643)

  Источник: [xpath.c:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4636) · [xpath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:125968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f3ed04a706cc6cd7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L125964)

  Преобразует набор узлов в его числовое значение

  **Результат:** числовое значение

  **Форма вызова [`xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L125964):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToNumber(input_ns)
  ```

  **Реализация C:** [xpath.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4567)

  Источник: [xpath.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4560) · [xpath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:125957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125957)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25b561b39584d0f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L125986)

  Преобразует набор узлов в его строковое значение.

  **Результат:** вновь выделенная string.

  **Форма вызова [`xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L125986):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToString(input_ns)
  ```

  **Реализация C:** [xpath.c:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4414)

  Источник: [xpath.c:4407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4407) · [xpath.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:125979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd6b329b6a767b3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L125821)

  Преобразует узел в его числовое значение

  **Результат:** числовое значение

  **Форма вызова [`xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L125821):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToNumber(input_node)
  ```

  <a id="worked-capi_a106e1bdb5922f71"></a>
  **Пример на LMX · `xmlXPathCastNodeToNumber`**

  Измерим отклонение результата `xmlXPathCastNodeToNumber` от опорного значения `reference`.

  ```lm2
  double: observed := document\xpath\libxml2\xmlXPathCastNodeToNumber(givenNode)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [xpath.c:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4556)

  Источник: [xpath.c:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4549) · [xpath.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-481) · [Адаптер LMX: document.lm2:125814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125814)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a106e1bdb5922f71).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L125832)

  Преобразует узел в его строковое значение.

  **Результат:** вновь выделенная string.

  **Форма вызова [`xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L125832):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToString(input_node)
  ```

  **Реализация C:** [xpath.c:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4403)

  Источник: [xpath.c:4396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4396) · [xpath.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:125825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_116b5d79e91d9071).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L125810)

  Сравните два узла по порядку документов

  **Результат:** -2 в случае ошибки 1, если первая точка < второй точки, 0, если это тот же узел, -1 в противном случае

  **Форма вызова [`xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L125810):**

  ```lm2
  document\xpath\libxml2\xmlXPathCmpNodes(input_node1 input_node2)
  ```

  **Реализация C:** [xpath.c:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2410)

  Источник: [xpath.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2401) · [xpath.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-462) · [Адаптер LMX: document.lm2:125801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125801)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_56129da47233a563).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125995)

  Освободите соединение NodeSet (а не сами узлы!).

  **Форма вызова [`xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125995):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSet(input_obj)
  ```

  **Реализация C:** [xpath.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3101)

  Источник: [xpath.c:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3095) · [xpath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:125990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_acb145861f2a8318).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126100)

  Освободите xmlXPathObject `obj` , но не освобождайте object в списке, вопреки #xmlXPathFreeObject.

  **Форма вызова [`xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126100):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSetList(input_obj)
  ```

  **Реализация C:** [xpath.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3288)

  Источник: [xpath.c:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3281) · [xpath.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:126095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126095)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff00d1e738ce1b1a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L125953)

  Реализует EXSLT — устанавливает function «имеют одинаковые узлы»: boolean set:has-same-node(node-set, node-set)

  **Результат:** true (1), если `nodes1` имеет общий узел с `nodes2`, false (0) в противном случае

  **Форма вызова [`xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L125953):**

  ```lm2
  document\xpath\libxml2\xmlXPathHasSameNodes(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3443)

  Источник: [xpath.c:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3433) · [xpathInternals.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:125944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4f6bdd608ed8ea6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L125706)

  Имя задано как NodeType.

  **Результат:** 1, если истинно, 0 в противном случае.

  **Форма вызова [`xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L125706):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNodeType(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [38]   NodeType ::=   'comment'
  | 'text'
  | 'processing-instruction'
  | 'node'

  </details>

  **Реализация C:** [xpath.c:8548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8548)

  Источник: [xpath.c:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8536) · [xpathInternals.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-538) · [Адаптер LMX: document.lm2:125699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e9f22d3a65b966a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125854)

  Создайте новый xmlXPathObject type NodeSet и инициализируйте его одним узлом `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125854):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSet(input_val)
  ```

  **Реализация C:** [xpath.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3191)

  Источник: [xpath.c:3183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3183) · [xpathInternals.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:125847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125847)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_acd886ae37d91a79).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126029)

  Создайте новый xmlXPathObject type NodeSet и инициализируйте его с помощью Nodeset `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126029):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSetList(input_val)
  ```

  **Реализация C:** [xpath.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3236)

  Источник: [xpath.c:3228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3228) · [xpathInternals.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:126022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e6655b0ffa4d6089).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L125518)

  function обхода для направления "ancestor": родительская ось содержит предков контекстного узла; предки узла context состоят из родителя узла context и родителя родительского узла и так далее; узлы упорядочены в обратном порядке документа; таким образом, родительским узлом является первый узел на оси, а родительским узлом является второй узел на оси.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L125518):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestor(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6425)

  Источник: [xpath.c:6412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6412) · [xpathInternals.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2331c8f066389730).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125528)

  function обхода для направления "ancestor-or-self". Ось «предок-или-сам» содержит узел context и предков узла context в обратном порядке документа; таким образом, узел context является первым узлом на оси, а родительский узел узла context — вторым; родительский элемент здесь определяется так же, как и родительская ось.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125528):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestorOrSelf(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6541)

  Источник: [xpath.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6529) · [xpathInternals.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-553) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_136db254f5501e96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L125536)

  function обхода для направления "attribute" TODO: поддержка DTD, унаследованных атрибутов по умолчанию.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L125536):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAttribute(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6852)

  Источник: [xpath.c:6843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6843) · [xpathInternals.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dd9a70a3927f7735).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L125545)

  function обхода для направления "child" Дочерняя ось содержит дочерние элементы контекстного узла в порядке документа.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L125545):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextChild(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6154)

  Источник: [xpath.c:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6145) · [xpathInternals.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1dccd4e627be737).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L125554)

  function обхода для направления "descendant": ось потомков содержит потомков узла context в порядке документа; потомок — ребенок или ребенок ребенка и так далее.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L125554):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendant(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6271)

  Источник: [xpath.c:6261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6261) · [xpathInternals.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c2406e78c225d37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125564)

  function обхода для направления "descendant-or-self": ось «потомок-или-сам» содержит узел context и потомков узла context в порядке документа; таким образом, узел context является первым узлом на оси, а первый дочерний узел узла context является вторым узлом на оси.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125564):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendantOrSelf(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6334)

  Источник: [xpath.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6322) · [xpathInternals.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6e55cd2b621363fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L125574)

  function обхода для направления "following" Следующая ось содержит все узлы в том же документе, что и узел context, которые находятся после узла context в порядке документа, исключая любых потомков и исключая узлы атрибутов и узлы namespace; узлы упорядочены в порядке документа

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L125574):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowing(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6622)

  Источник: [xpath.c:6610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6610) · [xpathInternals.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a473f1ba26ce3eb4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L125583)

  function обхода для направления "following-sibling" Ось следующих одноуровневых элементов содержит следующие одноуровневые элементы контекстного узла в порядке документа.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L125583):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowingSibling(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6558)

  Источник: [xpath.c:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6548) · [xpathInternals.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ce6af3d7716ad6c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L125593)

  function обхода для направления "namespace": ось namespace содержит узлы namespace контекстного узла; порядок узлов на этой оси определяется реализацией; ось будет пустой, если узел context не является элементом

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L125593):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextNamespace(input_ctxt input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мы оставляем узел namespace XML в конце списка.

  </details>

  **Реализация C:** [xpath.c:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6814)

  Источник: [xpath.c:6801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6801) · [xpathInternals.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-559) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c0179b31e930ceb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L125602)

  function обхода для направления "parent". Родительская ось содержит родительский узел контекстного узла, если таковой имеется.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L125602):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextParent(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6357)

  Источник: [xpath.c:6348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6348) · [xpathInternals.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b18b68d3c34a7b6e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L125612)

  function обхода для направления "preceding": предыдущая ось содержит все узлы в том же документе, что и узел context, которые находятся перед узлом context в порядке документа, исключая любых предков и исключая узлы атрибутов и узлы namespace; узлы упорядочены в обратном порядке документа

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L125612):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPreceding(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6705)

  Источник: [xpath.c:6693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6693) · [xpathInternals.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9e53e7962b56187d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L125622)

  function обхода для направления "preceding-sibling". Ось предшествующих одноуровневых элементов содержит предшествующих одноуровневых элементов контекстного узла в обратном порядке документа; первый предыдущий брат находится первым на оси; родственный узел, предшествующий этому узлу, является вторым на оси и так далее.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L125622):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPrecedingSibling(input_ctxt input_cur)
  ```

  **Реализация C:** [xpath.c:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6587)

  Источник: [xpath.c:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6576) · [xpathInternals.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_13da1c9cc7da54f3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L125630)

  Некоторые процедуры навигации по осям.

  **Результат:** следующий элемент после этой оси

  **Форма вызова [`xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L125630):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextSelf(input_ctxt input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function обхода для направления "self". Собственная ось содержит только сам узел context.

  </details>

  **Реализация C:** [xpath.c:6138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6138)

  Источник: [xpath.c:6129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6129) · [xpathInternals.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:125506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bbe4a51e2831d3f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L124877)

  Реализует function EXSLT - Sets Leading(): набор узлов set:leading (набор узлов, набор узлов) `nodes` сортируется по порядку документов, затем вызывается exslSetsNodeLeadingSorted.

  **Результат:** узлы в `nodes`, которые предшествуют `node` в порядке документа, `nodes`, если `node` — это NULL, или пустой набор узлов, если `nodes` не содержит `node`.

  **Форма вызова [`xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L124877):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeading(input_nodes input_node)
  ```

  **Реализация C:** [xpath.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3512)

  Источник: [xpath.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3499) · [xpathInternals.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:124866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39110766223f5863).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L124886)

  Реализует function EXSLT - Sets Leading(): набор узлов set:leading (набор узлов, набор узлов)

  **Результат:** узлы в `nodes`, которые предшествуют `node` в порядке документа, `nodes`, если `node` — это NULL, или пустой набор узлов, если `nodes` не содержит `node`.

  **Форма вызова [`xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L124886):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeadingSorted(input_nodes input_node)
  ```

  **Реализация C:** [xpath.c:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3471)

  Источник: [xpath.c:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3460) · [xpathInternals.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:124866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_be4688766d06f67c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L124835)

  добавить новый xmlNode в существующий NodeSet

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L124835):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAdd(input_cur input_val)
  ```

  **Реализация C:** [xpath.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2804)

  Источник: [xpath.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2796) · [xpathInternals.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:124826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_be79368613a74724).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L124921)

  добавить новый узел namespace в существующий NodeSet

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L124921):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddNs(input_cur input_node input_ns)
  ```

  **Реализация C:** [xpath.c:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2761)

  Источник: [xpath.c:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2752) · [xpathInternals.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-486) · [Адаптер LMX: document.lm2:124910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f45c6352b08c814).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L124843)

  добавьте новый xmlNode к существующей оптимизированной версии NodeSet, когда мы уверены, что узел еще не находится в наборе.

  **Результат:** 0 в случае успеха и -1 в случае неудачи.

  **Форма вызова [`xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L124843):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddUnique(input_cur input_val)
  ```

  **Реализация C:** [xpath.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2845)

  Источник: [xpath.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2836) · [xpathInternals.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:124826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df0d656c26476ca5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L124851)

  Обработка NodeSet.

  **Результат:** true (1), если `cur` содержит `val`, false (0) в противном случае

  **Форма вызова [`xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L124851):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetContains(input_cur input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проверяет, содержит ли `cur` `val`

  </details>

  **Реализация C:** [xpath.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2707)

  Источник: [xpath.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2699) · [xpathInternals.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:124826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37a92dca2c59c8d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L125843)

  Создайте новый xmlNodeSet type double и значения `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L125843):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetCreate(input_val)
  ```

  **Реализация C:** [xpath.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2667)

  Источник: [xpath.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2660) · [xpath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:125836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0b55797bd5a7bccb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L124862)

  Удаляет xmlNode из существующего NodeSet.

  **Форма вызова [`xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L124862):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetDel(input_cur input_val)
  ```

  **Реализация C:** [xpath.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3052)

  Источник: [xpath.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3045) · [xpathInternals.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-516) · [Адаптер LMX: document.lm2:124855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_986eea66308cb631).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L126046)

  Действительно внутренние function

  **Форма вызова [`xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L126046):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetFreeNs(input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Узлы namespace в libxml не соответствуют семантике XPath. В наборе узлов узлы namespace дублируются, а следующий pointer устанавливается на родительский узел в семантике XPath. Проверьте, нужно ли освобождать такой узел

  </details>

  **Реализация C:** [xpath.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2647)

  Источник: [xpath.c:2639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2639) · [xpathInternals.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:126041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126041)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_461a7a5a5683b0ba).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L126018)

  Объединяет два набора узлов, все узлы из `val2` добавляются в `val1`, если `val1` равен NULL, создается новый набор и копируется из `val2`.

  **Результат:** `val1` после расширения или NULL в случае ошибки.

  **Форма вызова [`xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L126018):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetMerge(input_val1 input_val2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает `val1` в случае ошибки.

  </details>

  **Реализация C:** [xpath.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2880)

  Источник: [xpath.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2869) · [xpathInternals.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:126008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126008)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24d6dd3e31fdba9b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L124821)

  Удаляет запись из существующего списка NodeSet.

  **Форма вызова [`xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L124821):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetRemove(input_cur input_val)
  ```

  **Реализация C:** [xpath.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3083)

  Источник: [xpath.c:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3076) · [xpathInternals.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:124814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124814)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_09695513173c5723).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L126004)

  Сортировка набора узлов в порядке документа

  **Форма вызова [`xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L126004):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetSort(input_set)
  ```

  **Реализация C:** [xpath.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2552)

  Источник: [xpath.c:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2546) · [xpathInternals.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:125999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125999)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_886b5f1e3dfb4eff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L124896)

  Реализует function EXSLT - Sets Trailing(): набор узлов set:trailing (набор узлов, набор узлов) `nodes` сортируется по порядку документов, затем вызывается #xmlXPathNodeTrailingSorted.

  **Результат:** узлы в `nodes`, следующие за `node` в порядке документа, `nodes`, если `node` — это NULL, или пустой набор узлов, если `nodes` не содержит `node`.

  **Форма вызова [`xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L124896):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailing(input_nodes input_node)
  ```

  **Реализация C:** [xpath.c:3612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3612)

  Источник: [xpath.c:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3599) · [xpathInternals.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:124866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b767a34a8dcc5104).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L124905)

  Реализует function EXSLT - Sets Trailing(): набор узлов set:trailing (набор узлов, набор узлов)

  **Результат:** узлы в `nodes`, следующие за `node` в порядке документа, `nodes`, если `node` — это NULL, или пустой набор узлов, если `nodes` не содержит `node`.

  **Форма вызова [`xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L124905):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailingSorted(input_nodes input_node)
  ```

  **Реализация C:** [xpath.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3570)

  Источник: [xpath.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3559) · [xpathInternals.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:124866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ee19794d50863a75).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126266)

  Извлекает набор узлов из stack, при необходимости обрабатывая преобразование. Проверьте ошибку с помощью xmlXPathCheckError.

  **Результат:** набор узлов

  **Форма вызова [`xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126266):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNodeSet(input_ctxt)
  ```

  **Реализация C:** [xpath.c:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2123)

  Источник: [xpath.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2115) · [xpathInternals.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:126259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_61bb15b5aec05125).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L126318)

  Инициализировать context в корне документа

  **Форма вызова [`xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L126318):**

  ```lm2
  document\xpath\libxml2\xmlXPathRoot(input_ctxt)
  ```

  **Реализация C:** [xpath.c:6887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6887)

  Источник: [xpath.c:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6881) · [xpathInternals.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa50f9986cec588a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L124952)

  Устанавливает 'node' в качестве узла context. Узел должен находиться в том же документе, что и узел, связанный с context.

  **Результат:** -1 в случае ошибки или 0 в случае успеха.

  **Форма вызова [`xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L124952):**

  ```lm2
  document\xpath\libxml2\xmlXPathSetContextNode(input_node input_ctx)
  ```

  **Реализация C:** [xpath.c:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12098)

  Источник: [xpath.c:12089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12089) · [xpath.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:124943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124943)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_da87d1812cc2e5eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126036)

  Оберните Nodeset `val` в новый xmlXPathObject.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126036):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapNodeSet(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае ошибки набор узлов уничтожается и возвращается NULL.

  </details>

  **Реализация C:** [xpath.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3267)

  Источник: [xpath.c:3258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3258) · [xpathInternals.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:126022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e83a8c141f9ccb94).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-values"></a>
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `obj`, `doc` | Исходный scalar или XPath-объект для создания, преобразования, копирования или освобождения значения. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L124719)

  Преобразует boolean значение в его числовое значение

  **Результат:** числовое значение

  **Форма вызова [`xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L124719):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToNumber(input_val)
  ```

  **Реализация C:** [xpath.c:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4507)

  Источник: [xpath.c:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4500) · [xpath.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:124712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124712)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a05f83467d7971d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L124730)

  Преобразует boolean значение в его строковое значение.

  **Результат:** вновь выделенная string.

  **Форма вызова [`xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L124730):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToString(input_val)
  ```

  **Реализация C:** [xpath.c:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4354)

  Источник: [xpath.c:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4347) · [xpath.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:124723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124723)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b5ae4b443fec12b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124671)

  function преобразования к базовым type.

  **Результат:** boolean значение

  **Форма вызова [`xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124671):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToBoolean(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразует число в его boolean значение

  </details>

  **Реализация C:** [xpath.c:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4617)

  Источник: [xpath.c:4610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4610) · [xpath.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:124664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124664)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10e4a52b4b19d563).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L124696)

  Преобразует число в его строковое значение.

  **Результат:** вновь выделенная string.

  **Форма вызова [`xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L124696):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToString(input_val)
  ```

  <a id="worked-capi_195a69b43767252b"></a>
  **Пример на LMX · `xmlXPathCastNumberToString`**

  Сохраним адрес, возвращённый `xmlXPathCastNumberToString`, и проверим его перед обращением к данным.

  ```lm2
  @document\xpath\libxml2\xmlChar: address := document\xpath\libxml2\xmlXPathCastNumberToString(val)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xpath.c:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4370)

  Источник: [xpath.c:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4363) · [xpath.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:124689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_195a69b43767252b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125750)

  Преобразует string в ее boolean значение

  **Результат:** boolean значение

  **Форма вызова [`xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125750):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToBoolean(input_val)
  ```

  **Реализация C:** [xpath.c:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4630)

  Источник: [xpath.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4623) · [xpath.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:125743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125743)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4667d218bb4e32c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L125739)

  Преобразует string в ее числовое значение

  **Результат:** числовое значение

  **Форма вызова [`xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L125739):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToNumber(input_val)
  ```

  **Реализация C:** [xpath.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4520)

  Источник: [xpath.c:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4513) · [xpath.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:125732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8fe9af47c9ddcbb9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126160)

  Преобразует object XPath в его boolean значение.

  **Результат:** boolean значение

  **Форма вызова [`xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126160):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToBoolean(input_val)
  ```

  **Реализация C:** [xpath.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4656)

  Источник: [xpath.c:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4649) · [xpath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:126153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6870f8a049d661b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L126149)

  Преобразует object XPath в его числовое значение.

  **Результат:** числовое значение

  **Форма вызова [`xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L126149):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToNumber(input_val)
  ```

  **Реализация C:** [xpath.c:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4586)

  Источник: [xpath.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4579) · [xpath.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:126142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e26ae488f0bc4148).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L126172)

  Преобразует существующий object в его эквивалент string().

  **Результат:** выделенное строковое значение object NULL в случае ошибки.
  Вызывающий object должен освободить строковую memory с помощью #xmlFree.

  **Форма вызова [`xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L126172):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToString(input_val)
  ```

  **Реализация C:** [xpath.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4431)

  Источник: [xpath.c:4423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4423) · [xpath.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:126164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00236b0e20cce53d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L126117)

  Преобразует существующий object в его эквивалент boolean().

  **Результат:** новый object, старый освобождается (или операция производится непосредственно на `val`)

  **Форма вызова [`xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L126117):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertBoolean(input_val)
  ```

  **Реализация C:** [xpath.c:4695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4695)

  Источник: [xpath.c:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4687) · [xpath.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:126110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2acaa376cfcc080d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L126124)

  Преобразует существующий object в его эквивалент Number().

  **Результат:** новый object, старый освобождается (или операция производится непосредственно на `val`)

  **Форма вызова [`xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L126124):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertNumber(input_val)
  ```

  **Реализация C:** [xpath.c:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4598)

  Источник: [xpath.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4590) · [xpath.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:126110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df3bff6e94cb740c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L126131)

  Преобразует существующий object в его эквивалент string().

  **Результат:** новый object, старый освобождается (или операция производится непосредственно на `val`)

  **Форма вызова [`xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L126131):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertString(input_val)
  ```

  **Реализация C:** [xpath.c:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4469)

  Источник: [xpath.c:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4461) · [xpath.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:126110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52745d11ac5d3f19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L126106)

  Освободите object xmlXPathObject.

  **Форма вызова [`xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L126106):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeObject(input_obj)
  ```

  **Реализация C:** [xpath.c:4231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4231)

  Источник: [xpath.c:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4225) · [xpath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:126095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126095)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08781d7b1eb50e03).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L124741)

  Создайте новый xmlXPathObject boolean type и значения `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L124741):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewBoolean(input_val)
  ```

  **Реализация C:** [xpath.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4075)

  Источник: [xpath.c:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4068) · [xpathInternals.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:124734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddaa744c9a8c0bbc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L124659)

  Создайте новый xmlXPathObject строкового type и значения `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L124659):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewCString(input_val)
  ```

  **Реализация C:** [xpath.c:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4142)

  Источник: [xpath.c:4135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4135) · [xpathInternals.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:124652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124652)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_970e87f2db9a8ee6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L125796)

  Обработка context.

  **Результат:** только что выделенный xmlXPathContext. Звонящему необходимо будет освободить его.

  **Форма вызова [`xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L125796):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewContext(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый xmlXPathContext.

  </details>

  **Реализация C:** [xpath.c:4720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4720)

  Источник: [xpath.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4713) · [xpath.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:125789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62e510159010a5a5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L124707)

  Создайте новый xmlXPathObject type double и значения `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L124707):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewFloat(input_val)
  ```

  **Реализация C:** [xpath.c:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4056)

  Источник: [xpath.c:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4049) · [xpathInternals.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:124700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124700)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8ca06727aabc0a7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L125761)

  Создайте новый xmlXPathObject строкового type и значения `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L125761):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewString(input_val)
  ```

  **Реализация C:** [xpath.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4094)

  Источник: [xpath.c:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4087) · [xpathInternals.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:125754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125754)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_69c5a9b02645e019).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L125861)

  Создайте новый xmlXPathObject type Value Tree (XSLT) и инициализируйте его корнем дерева `val`.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L125861):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewValueTree(input_val)
  ```

  **Реализация C:** [xpath.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3217)

  Источник: [xpath.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3209) · [xpathInternals.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:125847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125847)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_916be68c045dea84).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L126138)

  выделить новую копию данного object

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L126138):**

  ```lm2
  document\xpath\libxml2\xmlXPathObjectCopy(input_val)
  ```

  **Реализация C:** [xpath.c:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4183)

  Источник: [xpath.c:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4176) · [xpath.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:126110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f2f6f65f4a9fc94).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L125694)

  Обертывает string в object XPath.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L125694):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapCString(input_val)
  ```

  **Реализация C:** [xpath.c:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4153)

  Источник: [xpath.c:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4146) · [xpathInternals.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:125687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125687)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d630772d77ab21b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L125682)

  Обертывает данные `val` в object XPath.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L125682):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapExternal(input_val)
  ```

  **Реализация C:** [xpath.c:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4164)

  Источник: [xpath.c:4157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4157) · [xpathInternals.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:125675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_438112e64db2329e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L125773)

  Обертывает string `val` в object XPath.

  **Результат:** вновь созданный object.

  **Форма вызова [`xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L125773):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapString(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает `val` в случае ошибки.

  </details>

  **Реализация C:** [xpath.c:4121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4121)

  Источник: [xpath.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4112) · [xpathInternals.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:125766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3acd304bbad02261).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Строковые функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L125284)

  Реализуйте function concat() XPath string concat(string, string, string*) function concat возвращает объединение своих argument.

  **Форма вызова [`xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L125284):**

  ```lm2
  document\xpath\libxml2\xmlXPathConcatFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7388)

  Источник: [xpath.c:7379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7379) · [xpathInternals.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_49ff79a23fcc23f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L125292)

  Реализуйте function contains() XPath boolean contains(string, string). function contains возвращает true, если первая string argument содержит вторую string argument, и в противном случае возвращает false.

  **Форма вызова [`xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L125292):**

  ```lm2
  document\xpath\libxml2\xmlXPathContainsFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7434)

  Источник: [xpath.c:7424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7424) · [xpathInternals.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-581) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f64303b40b0e401).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L125370)

  Реализуйте function XPath normalize-space(): string normalize-space(string?) function normalize-space возвращает string argument с пробелами, нормализованными путем удаления начальных и конечных пробелов и замены последовательности символов пробелов одним пробелом. Пробельные символы аналогичны разрешенным в версии S в XML. Если argument опущен, по умолчанию используется узел context, преобразованный в string, другими словами, значение узла context.

  **Форма вызова [`xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L125370):**

  ```lm2
  document\xpath\libxml2\xmlXPathNormalizeFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7697)

  Источник: [xpath.c:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7683) · [xpathInternals.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-586) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2cc126567ad30170).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L126255)

  Извлекает string из stack, при необходимости обрабатывая преобразование. Проверьте ошибку с помощью xmlXPathCheckError.

  **Результат:** string

  **Форма вызова [`xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L126255):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopString(input_ctxt)
  ```

  <a id="worked-capi_81f9709d689c93e5"></a>
  **Пример на LMX · `xmlXPathPopString`**

  Сохраним адрес, возвращённый `xmlXPathPopString`, и проверим его перед обращением к данным.

  ```lm2
  @document\xpath\libxml2\xmlChar: address := document\xpath\libxml2\xmlXPathPopString(ctxt)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xpath.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2099)

  Источник: [xpath.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2091) · [xpathInternals.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:126234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_81f9709d689c93e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L125411)

  Реализуйте function XPath Begins-with() Boolean Begins-With(string, String) function Begins-with возвращает true, если первая string argument начинается со второй string argument, и в противном случае возвращает false.

  **Форма вызова [`xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L125411):**

  ```lm2
  document\xpath\libxml2\xmlXPathStartsWithFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7467)

  Источник: [xpath.c:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7457) · [xpathInternals.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-582) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3eacab7ca5a47cf6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L125421)

  Реализуйте function XPath string() string string(object?) function string преобразует object в string следующим образом: — Набор узлов преобразуется в string путем возврата значения узла в наборе узлов, который находится первым в порядке документа.

  **Форма вызова [`xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L125421):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function XPath string() string string(object?) function string преобразует object в string следующим образом: — Набор узлов преобразуется в string путем возврата значения узла в наборе узлов, который находится первым в порядке документа.

  Если набор узлов пуст, возвращается пустая string. - Число преобразуется в string следующим образом: + NaN преобразуется в string NaN + положительный ноль преобразуется в string 0 + отрицательный ноль преобразуется в string 0 + положительная бесконечность преобразуется в string Infinity + отрицательная бесконечность преобразуется в string -Infinity + если число является целым, то число представляется в десятичной форме как число без десятичной точки и без ведущих нулей, ему предшествует знак минус (-), если число отрицательное + в противном случае число представляется в десятичной форме как число, включающее десятичную точку, по крайней мере, с одной цифрой перед десятичной точкой и хотя бы с одной цифрой после десятичной точки, которому предшествует знак минус (-), если число отрицательное; перед десятичной запятой не должно быть ведущих нулей, за исключением, возможно, одной обязательной цифры непосредственно перед десятичной запятой; Помимо одной обязательной цифры после десятичной точки, должно быть столько цифр, но только столько, сколько необходимо, чтобы однозначно отличить число от всех других числовых значений IEEE 754 . - boolean значение false преобразуется в string false. boolean значение true преобразуется в string true.

  Если argument опущен, по умолчанию используется набор узлов, единственным member которого является узел context.

  </details>

  **Реализация C:** [xpath.c:7312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7312)

  Источник: [xpath.c:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7276) · [xpathInternals.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-578) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d168a95d067ec269).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L125430)

  Реализуйте function XPath string-length(). string-length(string?) String-length возвращает количество символов в string (см. [3.6 Strings]). Если argument опущен, по умолчанию используется узел context, преобразованный в string, другими словами, значение узла context.

  **Форма вызова [`xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L125430):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringLengthFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7350)

  Источник: [xpath.c:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7338) · [xpathInternals.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77616555082f0edb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L125440)

  Реализуйте function XPath substring-after() string substring-after(string, string) function substring-after возвращает подстроку первой string argument, которая следует за первым вхождением второй string argument в первую string argument, или пустую string, если первая string argument не содержит вторую string argument. Например, substring-after("1999/04/01","/") returns 04/01, и substring-after("1999/04/01","19") returns 99/04/01.

  **Форма вызова [`xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L125440):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringAfterFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7652)

  Источник: [xpath.c:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7638) · [xpathInternals.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_244a98e0817d89e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L125450)

  Реализуйте function XPath substring-before() string substring-before(string, string) function substring-before возвращает подстроку первой string argument, которая предшествует первому вхождению второй string argument в первую string argument, или пустую string, если первая string argument не содержит вторую string argument. Например, substring-before("1999/04/01","/")  возвращает 1999.

  **Форма вызова [`xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L125450):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringBeforeFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7607)

  Источник: [xpath.c:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7594) · [xpathInternals.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-584) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a58b934577d8299).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L125460)

  Реализуйте function XPath substring() string substring(string, Number, Number?) function substring возвращает подстроку первого argument, начиная с позиции, указанной во втором argument, с длиной, указанной в третьем argument. Например, substring("12345",2,3)  возвращает "234". Если третий argument не указан, она возвращает подстроку, начиная с позиции, указанной во втором argument, и продолжая до конца string.

  **Форма вызова [`xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L125460):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function XPath substring() string substring(string, Number, Number?) function substring возвращает подстроку первого argument, начиная с позиции, указанной во втором argument, с длиной, указанной в третьем argument. Например, substring("12345",2,3)  возвращает "234". Если третий argument не указан, она возвращает подстроку, начиная с позиции, указанной во втором argument, и продолжая до конца string.

  Например, substring("12345",2)  возвращает "2345". Точнее, каждый символ string (см. [3.6 Strings]) имеет числовую позицию: позиция первого символа — 1, позиция второго символа — 2 и т. д. Возвращаемая подстрока содержит те символы, у которых позиция символа больше или равна второму argument и, если указан третий argument, меньше суммы использованных второго и третьего argument; для приведенного выше следуйте стандартным правилам IEEE 754 .

  Таким образом: - substring("12345", 1.5, 2.6) returns "234" - substring("12345", 0, 3) returns "12" - substring("12345", 0 div 0, 3) returns. "" - подстрока("12345", 1, 0 div 0) возвращает "" - подстрока("12345", -42, 1 div 0) возвращает "12345" - подстрока("12345", -1 div 0, 1 div 0) возвращает ""

  </details>

  **Реализация C:** [xpath.c:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7520)

  Источник: [xpath.c:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7492) · [xpathInternals.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_05d0c3bfdc5a6f6c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L125477)

  Реализуйте function Translate() XPath stringtranslate(string, string, string) function перевода возвращает первую string argument, в которой вхождения символов во второй string argument заменены символом в соответствующей позиции в третьей string argument. Например, write("bar","abc","ABC") возвращает string BAr. Если во второй string argument есть символ, а в соответствующей позиции в третьей string argument нет символа (поскольку вторая string argument длиннее третьей string argument), то вхождения этого символа в первую string argument удаляются.

  **Форма вызова [`xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L125477):**

  ```lm2
  document\xpath\libxml2\xmlXPathTranslateFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function Translate() XPath stringtranslate(string, string, string) function перевода возвращает первую string argument, в которой вхождения символов во второй string argument заменены символом в соответствующей позиции в третьей string argument. Например, write("bar","abc","ABC") возвращает string BAr. Если во второй string argument есть символ, а в соответствующей позиции в третьей string argument нет символа (поскольку вторая string argument длиннее третьей string argument), то вхождения этого символа в первую string argument удаляются.

  Например, Translation("--aaa--","abc-","ABC") возвращает "AAA". Если символ встречается во втором argument более одного раза string, то первое вхождение определяет символ замены. Если третья string argument длиннее второй string argument, лишние символы игнорируются.

  </details>

  **Реализация C:** [xpath.c:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7762)

  Источник: [xpath.c:7740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7740) · [xpathInternals.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-587) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cedc6b4dcf9c18ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Числа и логические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L125268)

  Реализация function boolean() XPath boolean boolean(object) boolean function преобразует свой argument в boolean значение следующим образом: - число истинно тогда и только тогда, когда оно не является ни положительным, ни отрицательным нулем, ни NaN - набор узлов истинен тогда и только тогда, когда он не пуст - string истинна тогда и только тогда, когда ее длина не равна нулю

  **Форма вызова [`xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L125268):**

  ```lm2
  document\xpath\libxml2\xmlXPathBooleanFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7863)

  Источник: [xpath.c:7850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7850) · [xpathInternals.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-597) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f7f00ae00512800).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L125276)

  Реализуйте function потолок() XPath. Number потолочная function возвращает наименьшее (ближайшее к отрицательной бесконечности) число, которое не меньше argument и является integer.

  **Форма вызова [`xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L125276):**

  ```lm2
  document\xpath\libxml2\xmlXPathCeilingFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:8079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8079)

  Источник: [xpath.c:8069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8069) · [xpathInternals.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_daa165285cffb5b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L125299)

  Реализуйте function count() XPath count(node-set)

  **Форма вызова [`xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L125299):**

  ```lm2
  document\xpath\libxml2\xmlXPathCountFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6950)

  Источник: [xpath.c:6942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6942) · [xpathInternals.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-574) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_834d9d0809ec9251).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L124769)

  Дамп содержимого object для целей отладки.

  **Форма вызова [`xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L124769):**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpObject(input_output input_cur input_depth)
  ```

  **Реализация C:** [xpath.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1226)

  Источник: [xpath.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1218) · [xpathInternals.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:124760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0750809b71b23cd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L125306)

  Реализуйте function false() XPath boolean false()

  **Форма вызова [`xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L125306):**

  ```lm2
  document\xpath\libxml2\xmlXPathFalseFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7916)

  Источник: [xpath.c:7908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7908) · [xpathInternals.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ba0554ab5bdf235).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L125314)

  Реализуйте function Floor() XPath. number Floor(number) function Floor возвращает наибольшее (ближайшее к положительной бесконечности) число, которое не превышает argument и является integer.

  **Форма вызова [`xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L125314):**

  ```lm2
  document\xpath\libxml2\xmlXPathFloorFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:8061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8061)

  Источник: [xpath.c:8051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8051) · [xpathInternals.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3165c93a8a12102).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L125025)

  Найдите в array Function context данную function.

  **Результат:** xmlXPathFunction или NULL, если не найден

  **Форма вызова [`xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L125025):**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookup(input_ctxt input_name)
  ```

  **Реализация C:** [xpath.c:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3743)

  Источник: [xpath.c:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3734) · [xpathInternals.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:125016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd9ec30bb864cc57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125083)

  Найдите в array Function context данную function.

  **Результат:** xmlXPathFunction или NULL, если не найден

  **Форма вызова [`xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125083):**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookupNS(input_ctxt input_name input_ns_uri)
  ```

  **Реализация C:** [xpath.c:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3757)

  Источник: [xpath.c:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3747) · [xpathInternals.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:125072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d0de7de8028571b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L125324)

  Реализуйте function id() XPath node-set id(object). function id выбирает элементы по их уникальному ID (см. [5.2.1 Unique IDs]). Если argument id имеет type набора узлов, то результатом является объединение результата применения id к строковому значению каждого из узлов в наборе узлов argument.

  **Форма вызова [`xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L125324):**

  ```lm2
  document\xpath\libxml2\xmlXPathIdFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function id() XPath node-set id(object). function id выбирает элементы по их уникальному ID (см. [5.2.1 Unique IDs]). Если argument id имеет type набора узлов, то результатом является объединение результата применения id к строковому значению каждого из узлов в наборе узлов argument.

  Если argument id имеет любой другой type, он преобразуется в string, как если бы это был вызов строковой function; string разбивается на список token, разделенных пробелами (пробелами является любая последовательность символов, соответствующая продукции S); результатом является набор узлов, содержащий элементы в том же документе, что и узел context, который имеет уникальный ID, равный любому из token в списке.

  </details>

  **Реализация C:** [xpath.c:7047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7047)

  Источник: [xpath.c:7029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7029) · [xpathInternals.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fb4df294a906b5f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L125334)

  Реализуйте function lang() XPath boolean lang(string) function lang возвращает true или false в зависимости от того, совпадает ли язык узла context, указанный атрибутами xml:lang, с языком, указанным в string argument, или является его подъязыком. Язык узла context определяется значением атрибута xml:lang на узле context или, если узел context не имеет атрибута xml:lang, значением атрибута xml:lang на ближайшем предке узла context, который имеет атрибут xml:lang. Если такого атрибута нет, lang возвращает false.

  **Форма вызова [`xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L125334):**

  ```lm2
  document\xpath\libxml2\xmlXPathLangFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function lang() XPath boolean lang(string) function lang возвращает true или false в зависимости от того, совпадает ли язык узла context, указанный атрибутами xml:lang, с языком, указанным в string argument, или является его подъязыком. Язык узла context определяется значением атрибута xml:lang на узле context или, если узел context не имеет атрибута xml:lang, значением атрибута xml:lang на ближайшем предке узла context, который имеет атрибут xml:lang. Если такого атрибута нет, lang возвращает false.

  Если такой атрибут существует, то lang возвращает true, если значение атрибута равно регистру argument, игнорирующему регистр, или если существует какой-либо суффикс, начинающийся с -, такой, что значение атрибута равно argument, игнорирующему этот суффикс значения атрибута и игнорирующему регистр.

  </details>

  **Реализация C:** [xpath.c:7942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7942)

  Источник: [xpath.c:7921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7921) · [xpathInternals.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa608e8d0606b372).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L125341)

  Официальное ядро function XPath.

  **Форма вызова [`xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L125341):**

  ```lm2
  document\xpath\libxml2\xmlXPathLastFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализуйте function Last() XPath. Number Last() function Last возвращает количество узлов в списке узлов context.

  </details>

  **Реализация C:** [xpath.c:6911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6911)

  Источник: [xpath.c:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6902) · [xpathInternals.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76aeed998620556b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L125351)

  Реализуйте function local-name() XPath string local-name(node-set?) function local-name возвращает string, содержащую локальную часть имени узла в argument node-set, который находится первым в порядке документа. Если набор узлов пуст или первый узел не имеет имени, возвращается пустая string. Если argument опущен, по умолчанию используется узел context.

  **Форма вызова [`xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L125351):**

  ```lm2
  document\xpath\libxml2\xmlXPathLocalNameFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7108)

  Источник: [xpath.c:7095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7095) · [xpathInternals.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-576) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2b0d15d8f6776da).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L125360)

  Реализуйте function namespace-uri() XPath string namespace-uri(node-set?) function namespace-uri возвращает string, содержащую namespace URI расширенного имени узла в argument node-set, который является первым в порядке документа. Если набор узлов пуст, первый узел не имеет имени или расширенное имя не имеет namespace URI, возвращается пустая string. Если argument опущен, по умолчанию используется узел context.

  **Форма вызова [`xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L125360):**

  ```lm2
  document\xpath\libxml2\xmlXPathNamespaceURIFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7164)

  Источник: [xpath.c:7150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7150) · [xpathInternals.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1661075d068378ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L125378)

  Реализуйте function XPath not() boolean not(boolean) function not возвращает true, если ее argument имеет значение false, и false в противном случае.

  **Форма вызова [`xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L125378):**

  ```lm2
  document\xpath\libxml2\xmlXPathNotFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7888)

  Источник: [xpath.c:7878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7878) · [xpathInternals.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-588) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d29b9e7ef9c3202).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L125385)

  Реализуйте function номер () XPath номер (object?)

  **Форма вызова [`xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L125385):**

  ```lm2
  document\xpath\libxml2\xmlXPathNumberFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7987)

  Источник: [xpath.c:7979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7979) · [xpathInternals.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-592) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fbcb0dbcee036416).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L126219)

  Получите узел context context XPath.

  **Результат:** контекстный узел.

  boolean значение

  **Форма вызова [`xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L126219):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopBoolean(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Извлекает boolean значение из stack, при необходимости обрабатывая преобразование.
  Проверьте ошибку с помощью xmlXPathCheckError.

  </details>

  **Реализация C:** [xpath.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2049)

  Источник: [xpath.c:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2041) · [xpathInternals.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:126198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e3725aded023d02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L126230)

  Извлекает внешний object из stack, при необходимости обрабатывая преобразование. Проверьте ошибку с помощью xmlXPathCheckError.

  **Результат:** object

  **Форма вызова [`xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L126230):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopExternal(input_ctxt)
  ```

  **Реализация C:** [xpath.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2151)

  Источник: [xpath.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2143) · [xpathInternals.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:126223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26b350dd73930988).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L126194)

  Извлекает число из stack, при необходимости обрабатывая преобразование. Проверьте ошибку с помощью xmlXPathCheckError.

  **Результат:** число

  **Форма вызова [`xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L126194):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNumber(input_ctxt)
  ```

  <a id="worked-capi_52e00a71d1694920"></a>
  **Пример на LMX · `xmlXPathPopNumber`**

  Измерим отклонение результата `xmlXPathPopNumber` от опорного значения `reference`.

  ```lm2
  double: observed := document\xpath\libxml2\xmlXPathPopNumber(ctxt)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [xpath.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2074)

  Источник: [xpath.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2066) · [xpathInternals.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:126187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52e00a71d1694920).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L125394)

  Реализуйте function позиции() XPath номер позиции() function позиции возвращает позицию узла context в списке узлов context. Первая позиция — 1, поэтому последняя позиция будет равна последней().

  **Форма вызова [`xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L125394):**

  ```lm2
  document\xpath\libxml2\xmlXPathPositionFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6932)

  Источник: [xpath.c:6921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6921) · [xpathInternals.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-573) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a6efa668ae9d674).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L126072)

  **Форма вызова [`xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L126072):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterAllFunctions(input_ctxt)
  ```

  **Реализация C:** [xpath.c:12149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-12149)

  Источник: [xpathInternals.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:126061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c14c33b83b1bf2c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L125166)

  Зарегистрируйте новую function. Если `f` равен NULL, регистрация function отменяется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L125166):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFunc(input_ctxt input_name input_f)
  ```

  **Реализация C:** [xpath.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3674)

  Источник: [xpath.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3665) · [xpathInternals.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:125155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288cdb32cc5dcebd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L125212)

  function переадресации поиска.

  **Форма вызова [`xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L125212):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncLookup(input_ctxt input_f input_funcCtxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Регистрирует внешний механизм для поиска function.

  </details>

  **Реализация C:** [xpath.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3725)

  Источник: [xpath.c:3717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3717) · [xpathInternals.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:125203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_603fcd6b59623764).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L125134)

  Зарегистрируйте новую function. Если `f` равен NULL, регистрация function отменяется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L125134):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncNS(input_ctxt input_name input_ns_uri input_f)
  ```

  **Реализация C:** [xpath.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3689)

  Источник: [xpath.c:3679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3679) · [xpathInternals.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:125121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7bedef9adde3b3ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126078)

  Очистка данных context XPath, связанных с зарегистрированными function.

  **Форма вызова [`xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126078):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredFuncsCleanup(input_ctxt)
  ```

  **Реализация C:** [xpath.c:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3807)

  Источник: [xpath.c:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3801) · [xpathInternals.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:126061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bd1ac4478c72dc6c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L125403)

  Реализуйте function XPath round(). round(number) function round возвращает число, ближайшее к argument и являющееся integer. Если таких чисел два, то возвращается то, которое ближе всего к положительной бесконечности.

  **Форма вызова [`xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L125403):**

  ```lm2
  document\xpath\libxml2\xmlXPathRoundFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8103)

  Источник: [xpath.c:8092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8092) · [xpathInternals.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_07551d2f160be7ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L125468)

  Реализуйте function sum() XPath. sum(node-set) function sum возвращает сумму значений узлов в argument node-set.

  **Форма вызова [`xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L125468):**

  ```lm2
  document\xpath\libxml2\xmlXPathSumFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:8029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8029)

  Источник: [xpath.c:8019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-8019) · [xpathInternals.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e397fa5142837424).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L125484)

  Реализуйте function true() XPath boolean true()

  **Форма вызова [`xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L125484):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrueFunction(input_ctxt input_nargs)
  ```

  **Реализация C:** [xpath.c:7903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7903)

  Источник: [xpath.c:7895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-7895) · [xpathInternals.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:125259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a0cdf6e15c96faf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L126277)

  Извлекает верхний object XPath из stack значений.

  **Результат:** object XPath только что удален

  **Форма вызова [`xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L126277):**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePop(input_ctxt)
  ```

  **Реализация C:** [xpath.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1978)

  Источник: [xpath.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1971) · [xpathInternals.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:126270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_131c8804fa60f879).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-context"></a>
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L126287)

  Реализуйте операцию добавления к object XPath: числовые operator преобразуют свои операнды в числа, как если бы они вызывали function чисел.

  **Форма вызова [`xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L126287):**

  ```lm2
  document\xpath\libxml2\xmlXPathAddValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5991)

  Источник: [xpath.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5983) · [xpathInternals.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ded10846348ea894).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L125501)

  Реализуйте операцию сравнения для object XPath: `arg1` < `arg2` (1, 1, ... `arg1` <= `arg2` (1, 0, ... `arg1` > `arg2` (0, 1, ... `arg1` >= `arg2` (0, 0, ....

  **Результат:** 1, если сравнение прошло успешно, 0, если оно не удалось.

  **Форма вызова [`xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L125501):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompareValues(input_ctxt input_inf input_strict)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если ни один из сравниваемых object не является набором узлов и operator является <=, <, >=, >, тогда object сравниваются путем преобразования обоих object в числа и сравнения чисел в соответствии с IEEE 754. . Сравнение < будет истинным тогда и только тогда, когда первое число меньше второго числа. Сравнение <= будет истинным тогда и только тогда, когда первое число меньше или равно второму числу. Сравнение > будет истинным тогда и только тогда, когда первое число больше второго. Сравнение >= будет истинным тогда и только тогда, когда первое число больше или равно второму числу.

  </details>

  **Реализация C:** [xpath.c:5864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5864)

  Источник: [xpath.c:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5841) · [xpathInternals.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-530) · [Адаптер LMX: document.lm2:125489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e887f11e6c38c685).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L124998)

  Создает/освобождает cache object в context XPath. При активации object XPath (xmlXPathObject) будут кэшироваться внутри для повторного использования.

  **Результат:** 0, если настройка прошла успешно, и -1, если API или внутренние ошибки.

  **Форма вызова [`xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L124998):**

  ```lm2
  document\xpath\libxml2\xmlXPathContextSetCache(input_ctxt input_active input_value input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `options` должен быть установлен на 0, чтобы включить кэширование object XPath.
  Другие значения для `options` в настоящее время не действуют.

  `value` устанавливает максимальное количество object XPath, кэшируемых на слот.
  Есть два слота для object набора узлов и object разного типа.
  Используйте <0 для номера по умолчанию (100).

  </details>

  **Реализация C:** [xpath.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1577)

  Источник: [xpath.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1558) · [xpath.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:124984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c73836ce5842dab2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L124755)

  Создает дамп дерева скомпилированного выражения XPath.

  **Форма вызова [`xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L124755):**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpCompExpr(input_output input_comp input_depth)
  ```

  **Реализация C:** [xpath.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1474)

  Источник: [xpath.c:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1466) · [xpathInternals.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:124746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124746)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62dd17ecd545ce16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L125894)

  Реализует function EXSLT - Устанавливает разницу(): набор узлов, набор:разница (набор узлов, набор узлов)

  **Результат:** Разность двух node sets либо nodes1, если nodes2 пуст.

  **Форма вызова [`xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L125894):**

  ```lm2
  document\xpath\libxml2\xmlXPathDifference(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3303)

  Источник: [xpath.c:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3293) · [xpathInternals.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_550cbb81c199965c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L125874)

  Реализует function EXSLT - Sets Different(): набор узлов set:distinct (набор узлов) `nodes` сортируется по порядку документов, затем вызывается exslSetsDistinctSorted с отсортированным набором узлов.

  **Результат:** подмножество узлов, содержащихся в `nodes` или `nodes`, если оно пусто

  **Форма вызова [`xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L125874):**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinct(input_nodes)
  ```

  **Реализация C:** [xpath.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3425)

  Источник: [xpath.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3414) · [xpathInternals.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:125866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26530c2bc76e724a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L125881)

  Реализует function EXSLT - Sets Different(): набор узлов set:distinct (набор узлов)

  **Результат:** подмножество узлов, содержащихся в `nodes` или `nodes`, если оно пусто

  **Форма вызова [`xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L125881):**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinctSorted(input_nodes)
  ```

  **Реализация C:** [xpath.c:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3376)

  Источник: [xpath.c:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3367) · [xpathInternals.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:125866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8192329edc072cfb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L126292)

  **Форма вызова [`xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L126292):**

  ```lm2
  document\xpath\libxml2\xmlXPathDivValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6058)

  Источник: [xpathInternals.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-535) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281) · [xpath.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_43583401e61216e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126205)

  Реализуйте операцию равенства для содержимого object XPath: `arg1` == `arg2`.

  **Результат:** 0 или 1 в зависимости от результатов теста.

  **Форма вызова [`xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126205):**

  ```lm2
  document\xpath\libxml2\xmlXPathEqualValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:5702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5702)

  Источник: [xpath.c:5695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5695) · [xpathInternals.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:126198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de6fbfff926eb799).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L125255)

  Обработка ошибки XPath

  **Форма вызова [`xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L125255):**

  ```lm2
  document\xpath\libxml2\xmlXPathErr(input_ctxt input_error)
  ```

  **Реализация C:** [xpath.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-777)

  Источник: [xpath.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-770) · [xpathInternals.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:125248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67d6d0623580e8e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126056)

  Освободите memory, выделенную `comp`.

  **Форма вызова [`xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126056):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeCompExpr(input_comp)
  ```

  **Реализация C:** [xpath.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-970)

  Источник: [xpath.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-964) · [xpath.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:126051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ca042a9f564b60e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L126066)

  Освободите xmlXPathContext

  **Форма вызова [`xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L126066):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeContext(input_ctxt)
  ```

  **Реализация C:** [xpath.c:4762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4762)

  Источник: [xpath.c:4756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4756) · [xpath.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:126061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d93add72941a46ab).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L125670)

  **Форма вызова [`xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L125670):**

  ```lm2
  document\xpath\libxml2\xmlXPathInit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [xpath.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-180)

  Источник: [xpath.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-176) · [xpath.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:125665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125665)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e43873c1d780808).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L125902)

  Реализует function EXSLT — Устанавливает пересечение(): набор узлов: набор узлов:пересечение (набор узлов, набор узлов)

  **Результат:** набор узлов, включающий узлы, которые входят в оба набора узлов, переданных в качестве argument

  **Форма вызова [`xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L125902):**

  ```lm2
  document\xpath\libxml2\xmlXPathIntersection(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3341)

  Источник: [xpath.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3331) · [xpathInternals.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e2fb9f199c992a2c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L124678)

  Проверяет, является ли double бесконечностью.

  **Результат:** 1, если значение +бесконечное, -1, если -бесконечное, 0 в противном случае.

  **Форма вызова [`xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L124678):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsInf(input_val)
  ```

  <a id="worked-capi_650358de62fd89d5"></a>
  **Пример на LMX · `xmlXPathIsInf`**

  Сохраним ответ `xmlXPathIsInf` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := document\xpath\libxml2\xmlXPathIsInf(val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [xpath.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-265)

  Источник: [xpath.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-258) · [xpath.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:124664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124664)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_650358de62fd89d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L124685)

  Проверяет, является ли double NaN.

  **Результат:** 1, если значение равно NaN, 0 в противном случае.

  **Форма вызова [`xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L124685):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNaN(input_val)
  ```

  **Реализация C:** [xpath.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-250)

  Источник: [xpath.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-243) · [xpath.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:124664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-124664)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e13cd6aad20c374).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L125912)

  Реализует function EXSLT - Sets Leading(): node-set set:leading (node-set, node-set) `nodes1` и `nodes2` сортируются по порядку документов, затем вызывается exslSetsLeadingSorted.

  **Результат:** узлы в `nodes1`, которые предшествуют первому узлу в `nodes2` в порядке документа, `nodes1`, если `nodes2` равен NULL, или пустой, или пустой набор узлов, если `nodes1` не содержит `nodes2`

  **Форма вызова [`xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L125912):**

  ```lm2
  document\xpath\libxml2\xmlXPathLeading(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3548)

  Источник: [xpath.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3535) · [xpathInternals.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_29a54e3673adfec0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L125921)

  Реализует function EXSLT - Sets Leading(): набор узлов set:leading (набор узлов, набор узлов)

  **Результат:** узлы в `nodes1`, которые предшествуют первому узлу в `nodes2` в порядке документа, `nodes1`, если `nodes2` равен NULL, или пустой, или пустой набор узлов, если `nodes1` не содержит `nodes2`

  **Форма вызова [`xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L125921):**

  ```lm2
  document\xpath\libxml2\xmlXPathLeadingSorted(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3528)

  Источник: [xpath.c:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3517) · [xpathInternals.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_815755c60c10519c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L126305)

  Реализуйте операцию модификации для object XPath: `arg1` / `arg2` Числовые operator преобразуют свои операнды в числа, как если бы они вызывали function номера.

  **Форма вызова [`xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L126305):**

  ```lm2
  document\xpath\libxml2\xmlXPathModValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:6080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6080)

  Источник: [xpath.c:6072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6072) · [xpathInternals.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68d8053e4fd5bed2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L126312)

  Реализуйте операцию умножения для object XPath: числовые operator преобразуют свои операнды в числа, как если бы они вызывали function числа.

  **Форма вызова [`xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L126312):**

  ```lm2
  document\xpath\libxml2\xmlXPathMultValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:6035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6035)

  Источник: [xpath.c:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6027) · [xpathInternals.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6defbb6bce188531).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126212)

  Реализуйте операцию равенства для содержимого object XPath: `arg1` == `arg2`.

  **Результат:** 0 или 1 в зависимости от результатов теста.

  **Форма вызова [`xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126212):**

  ```lm2
  document\xpath\libxml2\xmlXPathNotEqualValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:5775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5775)

  Источник: [xpath.c:5768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5768) · [xpathInternals.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:126198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8dc1073419b8f99c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L125039)

  Найдите в array объявлений namespace context заданное имя namespace, связанное с данным префиксом.

  **Результат:** значение или NULL, если не найдено

  **Форма вызова [`xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L125039):**

  ```lm2
  document\xpath\libxml2\xmlXPathNsLookup(input_ctxt input_prefix)
  ```

  **Реализация C:** [xpath.c:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4005)

  Источник: [xpath.c:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3996) · [xpathInternals.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:125029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125029)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f102ce203be0b41a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L125785)

  function оценки.

  **Результат:** количество элементов, найденных в документе, или -1 в случае ошибки.

  **Форма вызова [`xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L125785):**

  ```lm2
  document\xpath\libxml2\xmlXPathOrderDocElems(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту процедуру, чтобы ускорить вычисления XPath для статических документов.
  Это помечает все узлы элемента порядком документа. Как и для информации о строке, порядок сохраняется в field element->content, фактически сохраненное значение - это номер узла (начиная с -1), чтобы можно было отличить его от номеров строк.

  </details>

  **Реализация C:** [xpath.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2364)

  Источник: [xpath.c:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2352) · [xpath.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:125778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125778)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64a73dd20392b66f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L125098)

  Расширение context.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L125098):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterNs(input_ctxt input_prefix input_ns_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте новое namespace. Если `ns_uri` равен NULL, регистрация namespace отменяется.

  </details>

  **Реализация C:** [xpath.c:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3960)

  Источник: [xpath.c:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3950) · [xpathInternals.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:125087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d7fc1fa7caf3eddc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L125150)

  Зарегистрируйте новое значение переменной. Если `value` равен NULL, регистрация переменной отменяется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L125150):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariable(input_ctxt input_name input_value)
  ```

  **Реализация C:** [xpath.c:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3831)

  Источник: [xpath.c:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3821) · [xpathInternals.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-421) · [Адаптер LMX: document.lm2:125139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e48b195741ab30d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125226)

  Переадресация поиска переменных.

  **Форма вызова [`xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125226):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableLookup(input_ctxt input_f input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  зарегистрировать внешний механизм для поиска переменных

  </details>

  **Реализация C:** [xpath.c:3874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3874)

  Источник: [xpath.c:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3866) · [xpathInternals.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:125217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d209e18a4ff2d866).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L125116)

  Зарегистрируйте новое значение переменной. Если `value` равен NULL, регистрация переменной отменяется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L125116):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableNS(input_ctxt input_name input_ns_uri input_value)
  ```

  **Реализация C:** [xpath.c:3847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3847)

  Источник: [xpath.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3836) · [xpathInternals.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:125103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa0efbdce6428ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126084)

  Очистка данных context XPath, связанных с зарегистрированными переменными.

  **Форма вызова [`xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126084):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredNsCleanup(input_ctxt)
  ```

  **Реализация C:** [xpath.c:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4033)

  Источник: [xpath.c:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4027) · [xpathInternals.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:126061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ddd0d2ca819af21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L126090)

  Очистка данных context XPath, связанных с зарегистрированными переменными.

  **Форма вызова [`xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L126090):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredVariablesCleanup(input_ctxt)
  ```

  **Реализация C:** [xpath.c:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3942)

  Источник: [xpath.c:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3936) · [xpathInternals.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:126061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d74acf28d9180dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L125198)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях. Если обработчик — NULL, обработчик ошибок будет деактивирован.

  **Форма вызова [`xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L125198):**

  ```lm2
  document\xpath\libxml2\xmlXPathSetErrorHandler(input_ctxt input_handler input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xpath.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4784)

  Источник: [xpath.c:4774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-4774) · [xpath.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:125188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_96c765bb57883456).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L126325)

  Реализуйте операцию вычитания для object XPath: числовые operator преобразуют свои операнды в числа, как если бы они вызывали function чисел.

  **Форма вызова [`xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L126325):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubValues(input_ctxt)
  ```

  **Реализация C:** [xpath.c:6013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6013)

  Источник: [xpath.c:6005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-6005) · [xpathInternals.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_838bd8628e29306d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L125931)

  Реализует function EXSLT - Sets Trailing(): node-set set:trailing (node-set, node-set) `nodes1` и `nodes2` сортируются по порядку документов, затем вызывается #xmlXPathTrailingSorted.

  **Результат:** узлы в `nodes1`, которые следуют за первым узлом в `nodes2` в порядке документа, `nodes1`, если `nodes2` равен NULL, или пустой, или пустой набор узлов, если `nodes1` не содержит `nodes2`

  **Форма вызова [`xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L125931):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailing(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3648)

  Источник: [xpath.c:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3635) · [xpathInternals.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6f8da4bbd83f6f52).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L125940)

  Реализует function EXSLT - Sets Trailing(): набор узлов set:trailing (набор узлов, набор узлов)

  **Результат:** узлы в `nodes1`, которые следуют за первым узлом в `nodes2` в порядке документа, `nodes1`, если `nodes2` равен NULL, или пустой, или пустой набор узлов, если `nodes1` не содержит `nodes2`

  **Форма вызова [`xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L125940):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailingSorted(input_nodes1 input_nodes2)
  ```

  **Реализация C:** [xpath.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3628)

  Источник: [xpath.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3617) · [xpathInternals.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:125885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68884cd86137e08f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L126332)

  Реализуйте унарную операцию - для object XPath. Числовые operator преобразуют свои операнды в числа, как если бы они вызывали function числа.

  **Форма вызова [`xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L126332):**

  ```lm2
  document\xpath\libxml2\xmlXPathValueFlipSign(input_ctxt)
  ```

  **Реализация C:** [xpath.c:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5976)

  Источник: [xpath.c:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-5968) · [xpathInternals.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:126281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-126281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f589ce2097a734f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L125661)

  Помещает новый object XPath поверх stack значений. Если значение равно NULL, в context анализатора записывается ошибка memory.

  **Результат:** количество элементов в stack значений или -1 в случае ошибки.

  **Форма вызова [`xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L125661):**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePush(input_ctxt input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае ошибки object уничтожается.

  </details>

  **Реализация C:** [xpath.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-2006)

  Источник: [xpath.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-1995) · [xpathInternals.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:125651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0142487b05107d3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125012)

  Найдите в array переменных context заданное значение переменной.

  **Результат:** копия значения или NULL, если не найдено

  **Форма вызова [`xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125012):**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookup(input_ctxt input_name)
  ```

  **Реализация C:** [xpath.c:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3891)

  Источник: [xpath.c:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3882) · [xpathInternals.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:125003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d861b445713c5c93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125068)

  Найдите в array переменных context заданное значение переменной.

  **Результат:** копия значения или NULL, если не найдена

  **Форма вызова [`xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125068):**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookupNS(input_ctxt input_name input_ns_uri)
  ```

  **Реализация C:** [xpath.c:3915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3915)

  Источник: [xpath.c:3905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-3905) · [xpathInternals.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:125057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_001a0653d1d3ad11).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L125243)

  Отчет об ошибках.

  **Форма вызова [`xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L125243):**

  ```lm2
  document\xpath\libxml2\xmlXPatherror(input_ctxt input_file input_line input_no)
  ```

  **Реализация C:** [xpath.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=ru#line-790)

  Источник: [xpathInternals.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:125231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125231) · [xpathInternals.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:125231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-125231)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_daa59cc0f13ed8c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XPath](https://ru.wikipedia.org/wiki/XPath) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md)
