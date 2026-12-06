# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Разбор XML и SAX](document-xml--parsing.ru.md) | 239 |
| [Потоковое чтение](document-xml--read.ru.md) | 83 |
| [Узлы, атрибуты и дерево](document-xml--tree.ru.md) | 171 |
| [Текст, кодировки и URI](document-xml--strings.ru.md) | 72 |
| [DTD и проверка документа](document-xml--validation.ru.md) | 134 |
| [Каталоги и внешние ресурсы](document-xml--catalogs.ru.md) | 94 |
| [Потоковая запись и сериализация](document-xml--write.ru.md) | 122 |
| [Память, ошибки и параметры](document-xml--utilities.ru.md) | 75 |

## Содержание

- [Шаблоны, регулярные выражения и автоматы](#purpose-patterns)
- [Получение внешних документов](#purpose-network)
- [Ввод, вывод и буферы](#purpose-io)

<a id="purpose-patterns"></a>
## Шаблоны, регулярные выражения и автоматы

Pattern сопоставляет шаблон с узлами XML, а автоматы задают переходы между состояниями. Компиляция подготавливает представление для повторного сопоставления.

### Шаблон пути и потоковое сопоставление

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `comp`, `stream`, `pattern`, `namespaces`, `name`, `ns`, `dict`, `flags` | Текст/скомпилированный шаблон пути и окружение namespace; stream хранит стек текущего пути, name/ns/nodeType описывают очередной узел. |

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L108368)

  Free up the memory allocated by `comp`

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreePattern(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L216) · [pattern.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4104191c4ee0c99).

- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L108374)

  Free up the memory allocated by all the elements of `comp`

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreePatternList(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L256) · [pattern.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8c1573992f99c54).

- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L108509)

  Free the stream context

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeStreamCtxt(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1542) · [pattern.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5990d4940586f60c).

- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L98619)

  Compile a pattern.

  **Результат:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternCompileSafe(pattern := input_pattern; dict := input_dict; flags := input_flags; namespaces := input_namespaces; patternOut := input_patternOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2065) · [pattern.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11a959fa37667ee0).

- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L108327)

  Check if the pattern must be looked at from the root.

  **Результат:** 1 if true, 0 if false and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternFromRoot(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2338) · [pattern.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c19eb807171847ae).

- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L108359)

  Get a streaming context for that pattern Use #xmlFreeStreamCtxt to free the context.

  **Результат:** a pointer to the context or NULL in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternGetStreamCtxt(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2234) · [pattern.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bb57b191ff8cd26).

- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L104115)

  Test whether the node matches the pattern

  **Результат:** 1 if it matches, 0 if it doesn't and -1 in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternMatch(comp := input_comp; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2210) · [pattern.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_504adcf6dcf62f37).

- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L108334)

  Check the maximum depth reachable by a pattern

  **Результат:** -2 if no limit (using //), otherwise the depth,
  and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternMaxDepth(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2289) · [pattern.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39c96492762a0ae4).

- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L108341)

  Check the minimum depth reachable by a pattern, 0 mean the / or . are part of the set.

  **Результат:** -1 in case of error otherwise the depth,

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternMinDepth(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2314) · [pattern.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fff975d22ba69cf6).

- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L108348)

  Check if the pattern is streamable i.e. #xmlPatternGetStreamCtxt should work.

  **Результат:** 1 if streamable, 0 if not and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatternStreamable(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2270) · [pattern.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a2945aa41b65f53f).

- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L98637)

  Compile a pattern.

  **Результат:** the compiled form of the pattern or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPatterncompile(pattern := input_pattern; dict := input_dict; flags := input_flags; namespaces := input_namespaces)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2193) · [pattern.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f04d436c85b1fcb3).

- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L108492)

  push one level from the stream.

  **Результат:** -1 in case of error, 0 otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStreamPop(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1994) · [pattern.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a510e8c2c6d1e8c1).

- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L104581)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Otherwise the function will act as if it has been given an element-node.

  **Результат:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStreamPush(stream := input_stream; name := input_name; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1925) · [pattern.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_14727a8fbe2a029f).

- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L104590)

  Push new attribute data onto the stream.

  **Результат:** -1 in case of error, 1 if the current state in the stream
  is a match and 0 otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStreamPushAttr(stream := input_stream; name := input_name; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1971) · [pattern.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6787248c3e97fb9).

- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L104611)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Different from #xmlStreamPush this function can be fed with nodes of type: element-, attribute-, text-, cdata-section-, comment- and processing-instruction-node.

  **Результат:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStreamPushNode(stream := input_stream; name := input_name; ns := input_ns; nodeType := input_nodeType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1945) · [pattern.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b9f862e4e5fa34a).

- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L108500)

  Query if the streaming pattern additionally needs to be fed with text-, cdata-section-, comment- and processing-instruction-nodes. If the result is 0 then only element-nodes and attribute-nodes need to be pushed.

  **Результат:** 1 in case of need of nodes of the above described types,
  0 otherwise. -1 on API errors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStreamWantsAnyNode(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pattern.c:2036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2036) · [pattern.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd7c181271118f53).

- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L104733)

  This tells the XML Reader to preserve all nodes matched by the pattern. The caller must also use #xmlTextReaderCurrentDoc to keep an handle on the resulting document once parsing has finished

  **Результат:** a non-negative number in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreservePattern(reader := input_reader; pattern := input_pattern; namespaces := input_namespaces)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3840) · [xmlreader.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_936ce7ac85ef8c70).

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L106920)

  Compile the automata into a Reg Exp ready for being executed. The automata should be free after this point.

  **Результат:** the compiled regexp or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataCompile(am := input_am)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6356) · [xmlautomata.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73c1265e67b2cbc2).

- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L106941)

  Initial state lookup

  **Результат:** the initial state of the automata

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataGetInitState(am := input_am)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5694) · [xmlautomata.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07df8119261b24cb).

- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L106909)

  Checks if an automata is determinist.

  **Результат:** 1 if true, 0 if not, and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataIsDeterminist(am := input_am)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6379) · [xmlautomata.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2374d5b61f79312d).

- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L100323)

  If `to` is NULL, this creates first a new target state in the automata and then adds a an ALL transition from the `from` state to the target state. That transition is an epsilon transition allowed only when all transitions from the `from` node have been activated.

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewAllTrans(am := input_am; from := input_from; to := input_to; lax := input_lax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6258) · [xmlautomata.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2dc667c7bbeae5e).

- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L100141)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans(am := input_am; from := input_from; to := input_to; token := input_token; min := input_min; max := input_max; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5990) · [xmlautomata.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73d72b15e254bb0a).

- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L100221)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans2(am := input_am; from := input_from; to := input_to; token := input_token; token2 := input_token2; min := input_min; max := input_max; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5894) · [xmlautomata.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de0a705aabe03bd0).

- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L100293)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will increment the counter provided

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountedTrans(am := input_am; from := input_from; to := input_to; counter := input_counter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6308) · [xmlautomata.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c90fdcbc5703584f).

- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L100101)

  Create a new counter

  **Результат:** the counter number or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounter(am := input_am; min := input_min; max := input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6283) · [xmlautomata.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8c58b7861cf116e2).

- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L100304)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will be allowed only if the counter is within the right range.

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounterTrans(am := input_am; from := input_from; to := input_to; counter := input_counter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6332) · [xmlautomata.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62ead8ceac0608b0).

- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L100274)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewEpsilon(am := input_am; from := input_from; to := input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6235) · [xmlautomata.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5328f496a6c28ae).

- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L100180)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by any value except (`token`,`token2`) Note that if `token2` is not NULL, then (X, NULL) won't match to follow the semantic of XSD \#\#other

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewNegTrans(am := input_am; from := input_from; to := input_to; token := input_token; token2 := input_token2; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5828) · [xmlautomata.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3794d415376009d).

- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L100156)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans(am := input_am; from := input_from; to := input_to; token := input_token; min := input_min; max := input_max; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6155) · [xmlautomata.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9543f77ca350f07d).

- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L100237)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans2(am := input_am; from := input_from; to := input_to; token := input_token; token2 := input_token2; min := input_min; max := input_max; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6066) · [xmlautomata.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7fa71123c535976e).

- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L106948)

  Create a new disconnected state in the automata

  **Результат:** the new state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewState(am := input_am)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:6220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6220) · [xmlautomata.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04f3d747cc7b6e5d).

- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L100257)

  Add a transition.

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition(am := input_am; from := input_from; to := input_to; token := input_token; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5726) · [xmlautomata.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76eb637c9ec92c89).

- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L100193)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by the value of `token`

  **Результат:** the target state or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition2(am := input_am; from := input_from; to := input_to; token := input_token; token2 := input_token2; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5770) · [xmlautomata.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dbc3e2c06b908f86).

- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L100115)

  Makes that state a final state

  **Результат:** 0 or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAutomataSetFinalState(am := input_am; state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5709) · [xmlautomata.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0faf7226d723b19).

- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L106930)

  Free an automata

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeAutomata(am := input_am)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5665) · [xmlautomata.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef5d71770a668b87).

- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L106391)

  Building API

  **Результат:** the new object or NULL in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewAutomata()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlregexp.c:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5635) · [xmlautomata.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_774b0c54f6a285af).

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L104140)

  Extract error information from the regexp execution. The parameter `string` will be updated with the value pushed and not accepted, the parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Результат:** 0 in case of success or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegExecErrInfo(exec := input_exec; string := input_string; nbval := input_nbval; nbneg := input_nbneg; values := input_values; terminal := input_terminal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4436) · [xmlregexp.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37d497b18f16a3b1).

- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L104196)

  Extract information from the regexp execution. The parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Результат:** 0 in case of success or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegExecNextValues(exec := input_exec; nbval := input_nbval; nbneg := input_nbneg; values := input_values; terminal := input_terminal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:4413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4413) · [xmlregexp.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6c1f11ec205426d).

- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L104174)

  Push one input token in the execution context

  **Результат:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString(exec := input_exec; value := input_value; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:4184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4184) · [xmlregexp.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b3dd04b21d789d73).

- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L104158)

  Push one input token in the execution context

  **Результат:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString2(exec := input_exec; value := input_value; value2 := input_value2; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:4201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4201) · [xmlregexp.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb4af7b2e00350f7).

- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L108417)

  Free the structures associated to a regular expression evaluation context.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegFreeExecCtxt(exec := input_exec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:3666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L3666) · [xmlregexp.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_22a11015eb53cdb2).

- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L108438)

  Free a regexp.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegFreeRegexp(regexp := input_regexp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5591) · [xmlregexp.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_901c4a0771c995a7).

- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L104227)

  The progressive API

  **Результат:** the new context

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegNewExecCtxt(comp := input_comp; callback := input_callback; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:3603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L3603) · [xmlregexp.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbd561e9ff74475c).

- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L96892)

  The POSIX like API

  **Результат:** the compiled expression or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegexpCompile(regexp := input_regexp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5475) · [xmlregexp.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cfa196f97efa8598).

- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L104210)

  Check if the regular expression matches a string.

  **Результат:** 1 if it matches, 0 if not and a negative value in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegexpExec(comp := input_comp; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5528) · [xmlregexp.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b83ad0672e4d4a19).

- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L108429)

  Check if the regular expression is deterministic.

  **Результат:** 1 if it yes, 0 if not and a negative value in case
  of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegexpIsDeterminist(comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.c:5542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5542) · [xmlregexp.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72e43d2b92ba2845).

- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L100059)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegexpPrint(output := input_output; regexp := input_regexp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlregexp.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4233b219c513477).

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L98651)

  Evaluate an XPointer expression.

  **Результат:** the xmlXPathObject resulting from the evaluation or NULL
  in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXPtrEval(str := input_str; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpointer.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpointer.c#L595) · [xpointer.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25050b49d133e7b1).

- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L101717)

  Functions.

  **Результат:** the xmlXPathContext just allocated.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXPtrNewContext(doc := input_doc; here := input_here; origin := input_origin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xpointer.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpointer.c#L572) · [xpointer.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae34408b12da7ffa).

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L106687)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPAuthHeader(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e159a90b65314056).

- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L106351)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPCleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nanohttp.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L24) · [nanohttp.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a6ed54e84f47c364).

- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L106711)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPClose(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_204366aa37c4d91e).

- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L106673)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPContentLength(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f7fa9c1e6274db).

- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L106692)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPEncoding(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6aca7df5bc60724).

- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L97686)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPFetch(URL := input_URL; filename := input_filename; contentType := input_contentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77d761177be086e3).

- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L106356)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPInit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nanohttp.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L17) · [nanohttp.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d0bbe59924a0ce3).

- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L97724)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethod(URL := input_URL; method := input_method; input := input_input; contentType := input_contentType; headers := input_headers; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d1f84c87560d1a19).

- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L97762)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethodRedir(URL := input_URL; method := input_method; input := input_input; contentType := input_contentType; redir := input_redir; headers := input_headers; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77c85085ee6a470a).

- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L106697)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMimeType(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a3b54dc6c65785f8).

- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L98283)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpen(URL := input_URL; contentType := input_contentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edaedf2106f7b7bf).

- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L98192)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpenRedir(URL := input_URL; contentType := input_contentType; redir := input_redir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2386403e898a9971).

- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L99746)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRead(ctx := input_ctx; dest := input_dest; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdb46916e59747b5).

- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L106702)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRedir(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_047b67719597c85a).

- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L106678)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPReturnCode(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_35ab21dfb551961c).

- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L99335)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPSave(ctxt := input_ctxt; filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0bc5011f5e2f645).

- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L96332)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPScanProxy(URL := input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanohttp.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_999f21d16578d648).

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L96536)

  if stat is not available on the target machine,

  **Результат:** 0 if stat fails, 2 if stat succeeds and the file is
  a directory, 1 otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckFilename(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L625) · [xmlIO.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb182d0fdc95d7f7).

- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L103805)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckHTTPInput(ctxt := input_ctxt; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaab9a35233f1b4).

- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L97639)

  check the compiled lib version against the include one.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckVersion(version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L66) · [xmlexports.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlexports.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_865b38068cd7cbfc).

- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106585)

  Interfaces for input

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupInputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlIO.c:2846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2846) · [xmlIO.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c74599ac68e6961).

- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L106659)

  **Результат:** 0 or -1 an error code case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFileClose(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1034) · [xmlIO.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8a10795fee2c6ce).

- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L96374)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFileMatch(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa54c07bff3fac4c).

- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L96390)

  **Результат:** an IO context or NULL in case or failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFileOpen(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L946) · [xmlIO.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7b7547100b950b8e).

- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L99772)

  **Результат:** the number of bytes read or < 0 in case of failure

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFileRead(context := input_context; buffer := input_buffer; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L960) · [xmlIO.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_168eaf0500a016b1).

- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L106664)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOHTTPClose(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b612567c44953abb).

- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L96380)

  IGNORE

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOHTTPMatch(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L355) · [xmlIO.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5332422e4e9a7761).

- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L96395)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpen(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58addad0b88a4272).

- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L98023)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpenW(post_uri := input_post_uri; compression := input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79f5dce2dd025752).

- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L99779)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIOHTTPRead(context := input_context; buffer := input_buffer; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6aab0cf2d6f129bb).

- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106483)

  Clear the top input callback from the input stack. this includes the compiled-in I/O.

  **Результат:** the number of input callback registered or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPopInputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlIO.c:2827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2827) · [xmlIO.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1c5757646c61a3).

- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106621)

  Registers the default compiled-in I/O handlers.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultInputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlIO.c:2819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2819) · [xmlIO.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5a0e0edaa5a7138).

- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L106361)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterHTTPPostCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nanohttp.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L298) · [xmlIO.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd66fbe6e088b682).

- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L99082)

  Register a new set of I/O callback for handling parser input.

  **Результат:** the registered handler number or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterInputCallbacks(matchFunc := input_matchFunc; openFunc := input_openFunc; readFunc := input_readFunc; closeFunc := input_closeFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlIO.c:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2792) · [xmlIO.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71a045f9dc980c1f).

[Все группы операторов](../operators.ru.md)
