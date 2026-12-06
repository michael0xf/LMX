# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xpath`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L112019) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L112063)

  Separate compilation/evaluation entry points.

  **Результат:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCompile(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11898) · [xpath.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdde3f736adcc364).

- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L112403)

  Evaluate the Precompiled XPath expression in the given context.

  **Результат:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEval(comp := input_comp; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11960) · [xpath.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9a911a2a16af39d4).

- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L112416)

  Applies the XPath boolean() function on the result of the given compiled expression.

  **Результат:** 1 if the expression evaluated to true, 0 if to false and
  -1 in API and internal errors.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEvalToBoolean(comp := input_comp; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11977) · [xpath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6beadce387b8b16).

- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L112584)

  Compile an XPath expression

  **Результат:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCtxtCompile(ctxt := input_ctxt; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11813) · [xpath.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde4a4f540369a4).

- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L112192)

  Evaluate the XPath Location Path in the given context.

  **Результат:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEval(str := input_str; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:12051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12051) · [xpath.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05f04405e4ef547e).

- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L113539)

  Parse and evaluate an XPath expression in the given context, then push the result on the context stack

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpr(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11993) · [xpathInternals.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ccce85227b0a0dff).

- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L112205)

  Alias for #xmlXPathEval.

  **Результат:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpression(str := input_str; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:12128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12128) · [xpath.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f18f8f8f1b24992a).

- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L112663)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Результат:** 1 if predicate is true, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalPredicate(ctxt := input_ctxt; res := input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11574) · [xpath.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_877716a89a8a41e1).

- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L113083)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Результат:** 1 if predicate is true, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEvaluatePredicateResult(ctxt := input_ctxt; res := input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:11610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11610) · [xpathInternals.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce46a79b1678cd8d).

- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L113654)

  Free up an xmlXPathParserContext

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeParserContext(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4873) · [xpathInternals.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6ffa4c6534c95f1).

- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L112218)

  Utilities to extend XPath.

  **Результат:** the xmlXPathParserContext just allocated.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewParserContext(str := input_str; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4799) · [xpathInternals.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25e3ec6c863ae240).

- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L112375)

  Evaluate the XPath Location Path in the given context. The node 'node' is set as the context node. The context node is not restored.

  **Результат:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeEval(node := input_node; str := input_str; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:12109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12109) · [xpath.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06f4053e27efa3fa).

- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L113597)

  Parse an XML non-colonized name.

  **Результат:** the nc name or NULL

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathParseNCName(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8139) · [xpathInternals.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e63b02e20dce665).

- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L113604)

  parse an XML name

  **Результат:** the name or NULL

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathParseName(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8191) · [xpathInternals.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8ec8d917df5d928).

- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L112052)

  Existing functions.

  **Результат:** the double value.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathStringEvalNumber(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8221) · [xpathInternals.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6d7391c12d93fb8).

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | Набор узлов, отдельный узел или два набора для сравнения/объединения. Namespace-узлы сохраняют связь с тем элементом, которому они принадлежат. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L113332)

  Converts a node-set to its boolean value

  **Результат:** the boolean value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToBoolean(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4636) · [xpath.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f3ed04a706cc6cd7).

- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L113321)

  Converts a node-set to its number value

  **Результат:** the number value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToNumber(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4560) · [xpath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25b561b39584d0f0).

- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L113343)

  Converts a node-set to its string value.

  **Результат:** a newly allocated string.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToString(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4407) · [xpath.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd6b329b6a767b3c).

- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L113178)

  Converts a node to its number value

  **Результат:** the number value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToNumber(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4549) · [xpath.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a106e1bdb5922f71).

- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L113189)

  Converts a node to its string value.

  **Результат:** a newly allocated string.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToString(node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4396) · [xpath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_116b5d79e91d9071).

- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L113167)

  Compare two nodes w.r.t document order

  **Результат:** -2 in case of error 1 if first point < second point, 0 if
  it's the same node, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCmpNodes(node1 := input_node1; node2 := input_node2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2401) · [xpath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_56129da47233a563).

- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L113352)

  Free the NodeSet compound (not the actual nodes !).

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSet(obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3095) · [xpath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acb145861f2a8318).

- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L113456)

  Free up the xmlXPathObject `obj` but don't deallocate the objects in the list contrary to #xmlXPathFreeObject.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSetList(obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3281) · [xpath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff00d1e738ce1b1a).

- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L113310)

  Implements the EXSLT - Sets has-same-nodes function: boolean set:has-same-node(node-set, node-set)

  **Результат:** true (1) if `nodes1` shares any node with `nodes2`, false (0)
  otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathHasSameNodes(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3433) · [xpathInternals.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4f6bdd608ed8ea6f).

- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L112041)

  Is the name given a NodeType one.

  **Результат:** 1 if true 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNodeType(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8536) · [xpathInternals.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e9f22d3a65b966a).

- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L113211)

  Create a new xmlXPathObject of type NodeSet and initialize it with the single Node `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSet(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3183) · [xpathInternals.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acd886ae37d91a79).

- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L113386)

  Create a new xmlXPathObject of type NodeSet and initialize it with the Nodeset `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSetList(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3228) · [xpathInternals.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6655b0ffa4d6089).

- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L112954)

  Traversal function for the "ancestor" direction the ancestor axis contains the ancestors of the context node; the ancestors of the context node consist of the parent of context node and the parent's parent and so on; the nodes are ordered in reverse document order; thus the parent is the first node on the axis, and the parent's parent is the second node on the axis

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestor(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6412) · [xpathInternals.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2331c8f066389730).

- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L112964)

  Traversal function for the "ancestor-or-self" direction he ancestor-or-self axis contains the context node and ancestors of the context node in reverse document order; thus the context node is the first node on the axis, and the context node's parent the second; parent here is defined the same as with the parent axis.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestorOrSelf(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6529) · [xpathInternals.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_136db254f5501e96).

- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L112972)

  Traversal function for the "attribute" direction TODO: support DTD inherited default attributes

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAttribute(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6843) · [xpathInternals.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dd9a70a3927f7735).

- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L112981)

  Traversal function for the "child" direction The child axis contains the children of the context node in document order.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextChild(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6145) · [xpathInternals.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1dccd4e627be737).

- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L112990)

  Traversal function for the "descendant" direction the descendant axis contains the descendants of the context node in document order; a descendant is a child or a child of a child and so on.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendant(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6261) · [xpathInternals.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2406e78c225d37).

- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L113000)

  Traversal function for the "descendant-or-self" direction the descendant-or-self axis contains the context node and the descendants of the context node in document order; thus the context node is the first node on the axis, and the first child of the context node is the second node on the axis

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendantOrSelf(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6322) · [xpathInternals.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6e55cd2b621363fb).

- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L113010)

  Traversal function for the "following" direction The following axis contains all nodes in the same document as the context node that are after the context node in document order, excluding any descendants and excluding attribute nodes and namespace nodes; the nodes are ordered in document order

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowing(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6610) · [xpathInternals.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a473f1ba26ce3eb4).

- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L113019)

  Traversal function for the "following-sibling" direction The following-sibling axis contains the following siblings of the context node in document order.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowingSibling(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6548) · [xpathInternals.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce6af3d7716ad6c0).

- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L113029)

  Traversal function for the "namespace" direction the namespace axis contains the namespace nodes of the context node; the order of nodes on this axis is implementation-defined; the axis will be empty unless the context node is an element

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextNamespace(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6801) · [xpathInternals.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c0179b31e930ceb).

- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L113038)

  Traversal function for the "parent" direction The parent axis contains the parent of the context node, if there is one.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextParent(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6348) · [xpathInternals.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b18b68d3c34a7b6e).

- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L113048)

  Traversal function for the "preceding" direction the preceding axis contains all nodes in the same document as the context node that are before the context node in document order, excluding any ancestors and excluding attribute nodes and namespace nodes; the nodes are ordered in reverse document order

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPreceding(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6693) · [xpathInternals.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9e53e7962b56187d).

- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L113058)

  Traversal function for the "preceding-sibling" direction The preceding-sibling axis contains the preceding siblings of the context node in reverse document order; the first preceding sibling is first on the axis; the sibling preceding that node is the second on the axis and so on.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPrecedingSibling(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6576) · [xpathInternals.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_13da1c9cc7da54f3).

- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L113066)

  Some of the axis navigation routines.

  **Результат:** the next element following that axis

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNextSelf(ctxt := input_ctxt; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6129) · [xpathInternals.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bbe4a51e2831d3f2).

- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L112314)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes` is sorted by document order, then exslSetsNodeLeadingSorted is called.

  **Результат:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeading(nodes := input_nodes; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3499) · [xpathInternals.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39110766223f5863).

- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L112323)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Результат:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeadingSorted(nodes := input_nodes; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3460) · [xpathInternals.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be4688766d06f67c).

- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L112272)

  add a new xmlNode to an existing NodeSet

  **Результат:** 0 in case of success, and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAdd(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2796) · [xpathInternals.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be79368613a74724).

- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L112358)

  add a new namespace node to an existing NodeSet

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddNs(cur := input_cur; node := input_node; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2752) · [xpathInternals.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f45c6352b08c814).

- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L112280)

  add a new xmlNode to an existing NodeSet, optimized version when we are sure the node is not already in the set.

  **Результат:** 0 in case of success and -1 in case of failure

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddUnique(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2836) · [xpathInternals.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df0d656c26476ca5).

- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L112288)

  NodeSet handling.

  **Результат:** true (1) if `cur` contains `val`, false (0) otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetContains(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2699) · [xpathInternals.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37a92dca2c59c8d2).

- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L113200)

  Create a new xmlNodeSet of type double and of value `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetCreate(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2660) · [xpath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0b55797bd5a7bccb).

- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L112299)

  Removes an xmlNode from an existing NodeSet

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetDel(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3045) · [xpathInternals.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_986eea66308cb631).

- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L113403)

  Really internal functions

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetFreeNs(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2639) · [xpathInternals.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_461a7a5a5683b0ba).

- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L113375)

  Merges two nodesets, all nodes from `val2` are added to `val1` if `val1` is NULL, a new set is created and copied from `val2`

  **Результат:** `val1` once extended or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetMerge(val1 := input_val1; val2 := input_val2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2869) · [xpathInternals.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24d6dd3e31fdba9b).

- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L112258)

  Removes an entry from an existing NodeSet list.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetRemove(cur := input_cur; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3076) · [xpathInternals.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09695513173c5723).

- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L113361)

  Sort the node set in document order

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetSort(set := input_set)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2546) · [xpathInternals.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_886b5f1e3dfb4eff).

- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L112333)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes` is sorted by document order, then #xmlXPathNodeTrailingSorted is called.

  **Результат:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailing(nodes := input_nodes; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3599) · [xpathInternals.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b767a34a8dcc5104).

- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L112342)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Результат:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailingSorted(nodes := input_nodes; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3559) · [xpathInternals.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ee19794d50863a75).

- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L113622)

  Pops a node-set from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Результат:** the node-set

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNodeSet(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2115) · [xpathInternals.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_61bb15b5aec05125).

- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L113674)

  Initialize the context to the root of the document

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRoot(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6881) · [xpathInternals.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa50f9986cec588a).

- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L112389)

  Sets 'node' as the context node. The node must be in the same document as that associated with the context.

  **Результат:** -1 in case of error or 0 if successful

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSetContextNode(node := input_node; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:12089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12089) · [xpath.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_da87d1812cc2e5eb).

- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L113393)

  Wrap the Nodeset `val` in a new xmlXPathObject

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapNodeSet(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3258) · [xpathInternals.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e83a8c141f9ccb94).

<a id="purpose-values"></a>
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `obj`, `doc` | Исходный scalar или XPath-объект для создания, преобразования, копирования или освобождения значения. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L112156)

  Converts a boolean to its number value

  **Результат:** the number value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToNumber(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4500) · [xpath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a05f83467d7971d8).

- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L112167)

  Converts a boolean to its string value.

  **Результат:** a newly allocated string.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4347) · [xpath.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5ae4b443fec12b4).

- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L112108)

  Conversion functions to basic types.

  **Результат:** the boolean value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4610) · [xpath.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10e4a52b4b19d563).

- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L112133)

  Converts a number to its string value.

  **Результат:** a newly allocated string.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4363) · [xpath.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_195a69b43767252b).

- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L112085)

  Converts a string to its boolean value

  **Результат:** the boolean value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4623) · [xpath.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4667d218bb4e32c5).

- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L112074)

  Converts a string to its number value

  **Результат:** the number value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToNumber(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4513) · [xpath.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8fe9af47c9ddcbb9).

- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L113516)

  Converts an XPath object to its boolean value

  **Результат:** the boolean value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4649) · [xpath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6870f8a049d661b).

- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L113505)

  Converts an XPath object to its number value

  **Результат:** the number value

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToNumber(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4579) · [xpath.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e26ae488f0bc4148).

- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L113528)

  Converts an existing object to its string() equivalent

  **Результат:** the allocated string value of the object, NULL in case of error.
  It's up to the caller to free the string memory with #xmlFree.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4423) · [xpath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_00236b0e20cce53d).

- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L113473)

  Converts an existing object to its boolean() equivalent

  **Результат:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4687) · [xpath.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2acaa376cfcc080d).

- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L113480)

  Converts an existing object to its number() equivalent

  **Результат:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertNumber(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4590) · [xpath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df3bff6e94cb740c).

- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L113487)

  Converts an existing object to its string() equivalent

  **Результат:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4461) · [xpath.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52745d11ac5d3f19).

- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L113462)

  Free up an xmlXPathObject object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeObject(obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4225) · [xpath.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08781d7b1eb50e03).

- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L112178)

  Create a new xmlXPathObject of type boolean and of value `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4068) · [xpathInternals.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaa744c9a8c0bbc).

- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L112029)

  Create a new xmlXPathObject of type string and of value `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewCString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4135) · [xpathInternals.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_970e87f2db9a8ee6).

- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L113153)

  Context handling.

  **Результат:** the xmlXPathContext just allocated. The caller will need to free it.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewContext(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4713) · [xpath.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62e510159010a5a5).

- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L112144)

  Create a new xmlXPathObject of type double and of value `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewFloat(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4049) · [xpathInternals.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8ca06727aabc0a7).

- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L112096)

  Create a new xmlXPathObject of type string and of value `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4087) · [xpathInternals.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69c5a9b02645e019).

- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L113218)

  Create a new xmlXPathObject of type Value Tree (XSLT) and initialize it with the tree root `val`

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNewValueTree(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3209) · [xpathInternals.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_916be68c045dea84).

- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L113494)

  allocate a new copy of a given object

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathObjectCopy(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4176) · [xpath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f2f6f65f4a9fc94).

- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L113700)

  Wraps a string into an XPath object.

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapCString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4146) · [xpathInternals.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d630772d77ab21b).

- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L113118)

  Wraps the `val` data into an XPath object.

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapExternal(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4157) · [xpathInternals.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_438112e64db2329e).

- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L113130)

  Wraps the `val` string into an XPath object.

  **Результат:** the newly created object.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4112) · [xpathInternals.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3acd304bbad02261).

### Строковые функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L112720)

  Implement the concat() XPath function string concat(string, string, string*) The concat function returns the concatenation of its arguments.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathConcatFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7379) · [xpathInternals.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49ff79a23fcc23f2).

- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L112728)

  Implement the contains() XPath function boolean contains(string, string) The contains function returns true if the first argument string contains the second argument string, and otherwise returns false.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathContainsFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7424) · [xpathInternals.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f64303b40b0e401).

- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L112806)

  Implement the normalize-space() XPath function string normalize-space(string?) The normalize-space function returns the argument string with white space normalized by stripping leading and trailing whitespace and replacing sequences of whitespace characters by a single space. Whitespace characters are the same allowed by the S production in XML. If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNormalizeFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7683) · [xpathInternals.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2cc126567ad30170).

- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L113611)

  Pops a string from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Результат:** the string

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPopString(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2091) · [xpathInternals.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81f9709d689c93e5).

- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L112847)

  Implement the starts-with() XPath function boolean starts-with(string, string) The starts-with function returns true if the first argument string starts with the second argument string, and otherwise returns false.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathStartsWithFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7457) · [xpathInternals.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3eacab7ca5a47cf6).

- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L112857)

  Implement the string() XPath function string string(object?) The string function converts an object to a string as follows: - A node-set is converted to a string by returning the value of the node in the node-set that is first in document order. If the node-set is empty, an empty string is returned. - A number is converted to a string as follows + NaN is converted to the string NaN + positive zero is converted to the string 0 + negative zero is converted to the string 0 + positive infinity is converted to the string Infinity + negative infinity is converted to the string -Infinity + if the number is an integer, the number is represented in decimal form as a Number with no decimal point and no leading zeros, preceded by a minus sign (-) if the number is negative + otherwise, the number is represented in decimal form as a Number including a decimal point with at least one digit before the decimal point and at least one digit after the decimal point, preceded by a minus sign (-) if the number is negative; there must be no leading zeros before the decimal point apart possibly from the one required digit immediately before the decimal point; beyond the one required digit after the decimal point there must be as many, but only as many, more digits as are needed to uniquely distinguish the number from all other IEEE 754 numeric values. - The boolean false value is converted to the string false. The boolean true value is converted to the string true.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathStringFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7276) · [xpathInternals.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d168a95d067ec269).

- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L112866)

  Implement the string-length() XPath function number string-length(string?) The string-length returns the number of characters in the string (see [3.6 Strings]). If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathStringLengthFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7338) · [xpathInternals.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77616555082f0edb).

- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L112876)

  Implement the substring-after() XPath function string substring-after(string, string) The substring-after function returns the substring of the first argument string that follows the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-after("1999/04/01","/") returns 04/01, and substring-after("1999/04/01","19") returns 99/04/01.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringAfterFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7638) · [xpathInternals.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_244a98e0817d89e9).

- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L112886)

  Implement the substring-before() XPath function string substring-before(string, string) The substring-before function returns the substring of the first argument string that precedes the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-before("1999/04/01","/") returns 1999.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringBeforeFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7594) · [xpathInternals.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a58b934577d8299).

- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L112896)

  Implement the substring() XPath function string substring(string, number, number?) The substring function returns the substring of the first argument starting at the position specified in the second argument with length specified in the third argument. For example, substring("12345",2,3) returns "234". If the third argument is not specified, it returns the substring starting at the position specified in the second argument and continuing to the end of the string. For example, substring("12345",2) returns "2345". More precisely, each character in the string (see [3.6 Strings]) is considered to have a numeric position: the position of the first character is 1, the position of the second character is 2 and so on. The returned substring contains those characters for which the position of the character is greater than or equal to the second argument and, if the third argument is specified, less than the sum of the second and third arguments; the comparisons and addition used for the above follow the standard IEEE 754 rules. Thus: - substring("12345", 1.5, 2.6) returns "234" - substring("12345", 0, 3) returns "12" - substring("12345", 0 div 0, 3) returns "" - substring("12345", 1, 0 div 0) returns "" - substring("12345", -42, 1 div 0) returns "12345" - substring("12345", -1 div 0, 1 div 0) returns ""

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7492) · [xpathInternals.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05d0c3bfdc5a6f6c).

- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L112913)

  Implement the translate() XPath function string translate(string, string, string) The translate function returns the first argument string with occurrences of characters in the second argument string replaced by the character at the corresponding position in the third argument string. For example, translate("bar","abc","ABC") returns the string BAr. If there is a character in the second argument string with no character at a corresponding position in the third argument string (because the second argument string is longer than the third argument string), then occurrences of that character in the first argument string are removed. For example, translate("--aaa--","abc-","ABC") returns "AAA". If a character occurs more than once in second argument string, then the first occurrence determines the replacement character. If the third argument string is longer than the second argument string, then excess characters are ignored.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathTranslateFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7740) · [xpathInternals.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cedc6b4dcf9c18ca).

### Числа и логические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L112704)

  Implement the boolean() XPath function boolean boolean(object) The boolean function converts its argument to a boolean as follows: - a number is true if and only if it is neither positive or negative zero nor NaN - a node-set is true if and only if it is non-empty - a string is true if and only if its length is non-zero

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathBooleanFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7850) · [xpathInternals.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f7f00ae00512800).

- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L112712)

  Implement the ceiling() XPath function number ceiling(number) The ceiling function returns the smallest (closest to negative infinity) number that is not less than the argument and that is an integer.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCeilingFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8069) · [xpathInternals.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa165285cffb5b4).

- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L112735)

  Implement the count() XPath function number count(node-set)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCountFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6942) · [xpathInternals.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_834d9d0809ec9251).

- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L112246)

  Dump the content of the object for debugging purposes

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpObject(output := input_output; cur := input_cur; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1218) · [xpathInternals.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0750809b71b23cd).

- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L112742)

  Implement the false() XPath function boolean false()

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFalseFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7908) · [xpathInternals.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ba0554ab5bdf235).

- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L112750)

  Implement the floor() XPath function number floor(number) The floor function returns the largest (closest to positive infinity) number that is not greater than the argument and that is an integer.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFloorFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8051) · [xpathInternals.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3165c93a8a12102).

- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L112544)

  Search in the Function array of the context for the given function.

  **Результат:** the xmlXPathFunction or NULL if not found

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookup(ctxt := input_ctxt; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3734) · [xpathInternals.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9ec30bb864cc57).

- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L112432)

  Search in the Function array of the context for the given function.

  **Результат:** the xmlXPathFunction or NULL if not found

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookupNS(ctxt := input_ctxt; name := input_name; ns_uri := input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3747) · [xpathInternals.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d0de7de8028571b).

- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L112760)

  Implement the id() XPath function node-set id(object) The id function selects elements by their unique ID (see [5.2.1 Unique IDs]). When the argument to id is of type node-set, then the result is the union of the result of applying id to the string value of each of the nodes in the argument node-set. When the argument to id is of any other type, the argument is converted to a string as if by a call to the string function; the string is split into a whitespace-separated list of tokens (whitespace is any sequence of characters matching the production S); the result is a node-set containing the elements in the same document as the context node that have a unique ID equal to any of the tokens in the list.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathIdFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7029) · [xpathInternals.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fb4df294a906b5f).

- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L112770)

  Implement the lang() XPath function boolean lang(string) The lang function returns true or false depending on whether the language of the context node as specified by xml:lang attributes is the same as or is a sublanguage of the language specified by the argument string. The language of the context node is determined by the value of the xml:lang attribute on the context node, or, if the context node has no xml:lang attribute, by the value of the xml:lang attribute on the nearest ancestor of the context node that has an xml:lang attribute. If there is no such attribute, then lang returns false. If there is such an attribute, then lang returns true if the attribute value is equal to the argument ignoring case, or if there is some suffix starting with - such that the attribute value is equal to the argument ignoring that suffix of the attribute value and ignoring case.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathLangFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7921) · [xpathInternals.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa608e8d0606b372).

- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L112777)

  The official core of XPath functions.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathLastFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6902) · [xpathInternals.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76aeed998620556b).

- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L112787)

  Implement the local-name() XPath function string local-name(node-set?) The local-name function returns a string containing the local part of the name of the node in the argument node-set that is first in document order. If the node-set is empty or the first node has no name, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathLocalNameFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7095) · [xpathInternals.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2b0d15d8f6776da).

- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L112796)

  Implement the namespace-uri() XPath function string namespace-uri(node-set?) The namespace-uri function returns a string containing the namespace URI of the expanded name of the node in the argument node-set that is first in document order. If the node-set is empty, the first node has no name, or the expanded name has no namespace URI, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNamespaceURIFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7150) · [xpathInternals.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1661075d068378ba).

- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L112814)

  Implement the not() XPath function boolean not(boolean) The not function returns true if its argument is false, and false otherwise.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNotFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7878) · [xpathInternals.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d29b9e7ef9c3202).

- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L112821)

  Implement the number() XPath function number number(object?)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNumberFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7979) · [xpathInternals.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbcb0dbcee036416).

- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L113575)

  Get the context node of an XPath context.

  **Результат:** the context node.

  the boolean

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPopBoolean(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2041) · [xpathInternals.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e3725aded023d02).

- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L113586)

  Pops an external object from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Результат:** the object

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPopExternal(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2143) · [xpathInternals.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26b350dd73930988).

- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L113550)

  Pops a number from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Результат:** the number

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNumber(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2066) · [xpathInternals.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52e00a71d1694920).

- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L112830)

  Implement the position() XPath function number position() The position function returns the position of the context node in the context node list. The first position is 1, and so the last position will be equal to last().

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathPositionFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6921) · [xpathInternals.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a6efa668ae9d674).

- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L113428)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterAllFunctions(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpathInternals.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c14c33b83b1bf2c8).

- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L112478)

  Register a new function. If `f` is NULL it unregisters the function

  **Результат:** 0 in case of success, -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFunc(ctxt := input_ctxt; name := input_name; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3665) · [xpathInternals.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288cdb32cc5dcebd).

- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L112613)

  Function Lookup forwarding.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncLookup(ctxt := input_ctxt; f := input_f; funcCtxt := input_funcCtxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3717) · [xpathInternals.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_603fcd6b59623764).

- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L112530)

  Register a new function. If `f` is NULL it unregisters the function

  **Результат:** 0 in case of success, -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncNS(ctxt := input_ctxt; name := input_name; ns_uri := input_ns_uri; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3679) · [xpathInternals.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7bedef9adde3b3ba).

- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L113434)

  Cleanup the XPath context data associated to registered functions

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredFuncsCleanup(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3801) · [xpathInternals.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1ac4478c72dc6c).

- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L112839)

  Implement the round() XPath function number round(number) The round function returns the number that is closest to the argument and that is an integer. If there are two such numbers, then the one that is closest to positive infinity is returned.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRoundFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8092) · [xpathInternals.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07551d2f160be7ae).

- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L112904)

  Implement the sum() XPath function number sum(node-set) The sum function returns the sum of the values of the nodes in the argument node-set.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSumFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:8019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8019) · [xpathInternals.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e397fa5142837424).

- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L112920)

  Implement the true() XPath function boolean true()

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathTrueFunction(ctxt := input_ctxt; nargs := input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:7895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7895) · [xpathInternals.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a0cdf6e15c96faf).

- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L113633)

  Pops the top XPath object from the value stack

  **Результат:** the XPath object just removed

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePop(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1971) · [xpathInternals.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_131c8804fa60f879).

<a id="purpose-context"></a>
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L113643)

  Implement the add operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathAddValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:5983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5983) · [xpathInternals.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ded10846348ea894).

- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L112937)

  Implement the compare operation on XPath objects: `arg1` < `arg2` (1, 1, ... `arg1` <= `arg2` (1, 0, ... `arg1` > `arg2` (0, 1, ... `arg1` >= `arg2` (0, 0, ...

  **Результат:** 1 if the comparison succeeded, 0 if it failed

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathCompareValues(ctxt := input_ctxt; inf := input_inf; strict := input_strict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5841) · [xpathInternals.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e887f11e6c38c685).

- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L112646)

  Creates/frees an object cache on the XPath context. If activates XPath objects (xmlXPathObject) will be cached internally to be reused.

  **Результат:** 0 if the setting succeeded, and -1 on API or internal errors.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathContextSetCache(ctxt := input_ctxt; active := input_active; value := input_value; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:1558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1558) · [xpath.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c73836ce5842dab2).

- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L112232)

  Dumps the tree of the compiled XPath expression.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpCompExpr(output := input_output; comp := input_comp; depth := input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1466) · [xpathInternals.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62dd17ecd545ce16).

- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L113251)

  Implements the EXSLT - Sets difference() function: node-set set:difference (node-set, node-set)

  **Результат:** the difference between the two node sets, or nodes1 if
  nodes2 is empty

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDifference(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3293) · [xpathInternals.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_550cbb81c199965c).

- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L113231)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set) `nodes` is sorted by document order, then exslSetsDistinctSorted is called with the sorted node-set

  **Результат:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinct(nodes := input_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3414) · [xpathInternals.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26530c2bc76e724a).

- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L113238)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set)

  **Результат:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinctSorted(nodes := input_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3367) · [xpathInternals.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8192329edc072cfb).

- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L113648)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathDivValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpathInternals.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43583401e61216e3).

- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L113561)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Результат:** 0 or 1 depending on the results of the test.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathEqualValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:5695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5695) · [xpathInternals.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de6fbfff926eb799).

- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L112691)

  Handle an XPath error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathErr(ctxt := input_ctxt; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L770) · [xpathInternals.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67d6d0623580e8e8).

- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L113413)

  Free up the memory allocated by `comp`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeCompExpr(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L964) · [xpath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ca042a9f564b60e).

- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L113423)

  Free up an xmlXPathContext

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeContext(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4756) · [xpath.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d93add72941a46ab).

- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L113106)

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathInit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xpath.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L176) · [xpath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e43873c1d780808).

- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L113259)

  Implements the EXSLT - Sets intersection() function: node-set set:intersection (node-set, node-set)

  **Результат:** a node set comprising the nodes that are within both the
  node sets passed as arguments

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathIntersection(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3331) · [xpathInternals.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2fb9f199c992a2c).

- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L112115)

  Checks whether a double is an infinity.

  **Результат:** 1 if the value is +Infinite, -1 if -Infinite, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathIsInf(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L258) · [xpath.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_650358de62fd89d5).

- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L112122)

  Checks whether a double is a NaN.

  **Результат:** 1 if the value is a NaN, 0 otherwise

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNaN(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L243) · [xpath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e13cd6aad20c374).

- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L113269)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then exslSetsLeadingSorted is called.

  **Результат:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathLeading(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3535) · [xpathInternals.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_29a54e3673adfec0).

- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L113278)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Результат:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathLeadingSorted(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3517) · [xpathInternals.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_815755c60c10519c).

- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L113661)

  Implement the mod operation on XPath objects: `arg1` / `arg2` The numeric operators convert their operands to numbers as if by calling the number function.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathModValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6072) · [xpathInternals.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68d8053e4fd5bed2).

- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L113668)

  Implement the multiply operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathMultValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6027) · [xpathInternals.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6defbb6bce188531).

- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L113568)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Результат:** 0 or 1 depending on the results of the test.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNotEqualValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:5768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5768) · [xpathInternals.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dc1073419b8f99c).

- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L112571)

  Search in the namespace declaration array of the context for the given namespace name associated to the given prefix

  **Результат:** the value or NULL if not found

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathNsLookup(ctxt := input_ctxt; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3996) · [xpathInternals.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f102ce203be0b41a).

- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L113142)

  Evaluation functions.

  **Результат:** the number of elements found in the document or -1 in case
  of error.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathOrderDocElems(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2352) · [xpath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64a73dd20392b66f).

- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L112462)

  Extending a context.

  **Результат:** 0 in case of success, -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterNs(ctxt := input_ctxt; prefix := input_prefix; ns_uri := input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3950) · [xpathInternals.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d7fc1fa7caf3eddc).

- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L112512)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Результат:** 0 in case of success, -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariable(ctxt := input_ctxt; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3821) · [xpathInternals.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e48b195741ab30d).

- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L112627)

  Variable Lookup forwarding.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableLookup(ctxt := input_ctxt; f := input_f; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3866) · [xpathInternals.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d209e18a4ff2d866).

- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L112496)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Результат:** 0 in case of success, -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableNS(ctxt := input_ctxt; name := input_name; ns_uri := input_ns_uri; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3836) · [xpathInternals.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa0efbdce6428ac).

- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L113440)

  Cleanup the XPath context data associated to registered variables

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredNsCleanup(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4027) · [xpathInternals.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ddd0d2ca819af21).

- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L113446)

  Cleanup the XPath context data associated to registered variables

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredVariablesCleanup(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3936) · [xpathInternals.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d74acf28d9180dd).

- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L112599)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSetErrorHandler(ctxt := input_ctxt; handler := input_handler; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:4774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4774) · [xpath.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96c765bb57883456).

- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L113681)

  Implement the subtraction operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathSubValues(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:6005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6005) · [xpathInternals.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_838bd8628e29306d).

- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L113288)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then #xmlXPathTrailingSorted is called.

  **Результат:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailing(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3635) · [xpathInternals.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f8da4bbd83f6f52).

- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L113297)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Результат:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailingSorted(nodes1 := input_nodes1; nodes2 := input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3617) · [xpathInternals.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68884cd86137e08f).

- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L113688)

  Implement the unary - operation on an XPath object The numeric operators convert their operands to numbers as if by calling the number function.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathValueFlipSign(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5968) · [xpathInternals.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f589ce2097a734f).

- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L113097)

  Pushes a new XPath object on top of the value stack. If value is NULL, a memory error is recorded in the parser context.

  **Результат:** the number of items on the value stack, or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePush(ctxt := input_ctxt; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1995) · [xpathInternals.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0142487b05107d3c).

- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L112557)

  Search in the Variable array of the context for the given variable value.

  **Результат:** a copy of the value or NULL if not found

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookup(ctxt := input_ctxt; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3882) · [xpathInternals.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d861b445713c5c93).

- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L112447)

  Search in the Variable array of the context for the given variable value.

  **Результат:** the a copy of the value or NULL if not found

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookupNS(ctxt := input_ctxt; name := input_name; ns_uri := input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpath.c:3905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3905) · [xpathInternals.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_001a0653d1d3ad11).

- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L112679)

  Error reporting.

  **Форма вызова:**

  ```lm2
  document\xpath\libxml2\xmlXPatherror(ctxt := input_ctxt; file := input_file; line := input_line; no := input_no)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpathInternals.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L325) · [xpathInternals.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa59cc0f13ed8c5).

[Все группы операторов](../operators.ru.md)
