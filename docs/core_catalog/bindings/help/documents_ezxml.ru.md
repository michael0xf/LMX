# documents:ezxml — справка по методам

Закреплённая версия исходников: `0.8.6`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `ezxml_attr`

Найдём атрибут `id` у элемента `<root/>`. Передадим имя как строку C. В документе нет значений атрибутов по умолчанию.

```lm2
OptionalIdentifier:
    document\markup\ezxml\ezxml_t: root
    const: @char: attribute
    return: const: @char
    run:
        return: document\markup\ezxml\ezxml_attr(root attribute)
```

Получим пустой указатель. По этому признаку можно отличить отсутствие атрибута от записанной пустой строки.

[`ezxml_attr`](#method-capi_d40db43917262b03)

## Практические примеры

- [Собрать XML-дерево и сохранить текст](#scenario-data_ezxml_roundtrip)

## Примеры вызовов

[`ezxml_child`](#worked-capi_992928b90745f64e) · [`ezxml_cut`](#worked-capi_23e3cb58bf89e52b) · [`ezxml_parse_file`](#worked-capi_465a455d60beba97)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5e5993d402406093"></a>
## `ezxml_add_child`

Добавляет дочерний тег. off — это offset дочернего тега относительно начала символьного содержимого родительского тега. Возвращает дочерний тег.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `name` | `const: @char` | Имя тега элемента для создания либо поиска. † |
| `off` | `size_t` | Байтовое смещение в тексте родителя, в котором вставляется дочерний элемент. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_add_child`](../document.lm2#L68363):**

```lm2
document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
```

**Реализация C:** [ezxml.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-892)

Источник: [ezxml.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-890) · [ezxml.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:68352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68352) · [ezxml.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:68352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68352)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

<a id="scenario-data_ezxml_roundtrip"></a>
**Собрать XML-дерево и сохранить текст**

Создадим элемент note с атрибутом и дочерним title. При сериализации амперсанд внутри текста превращается в XML-последовательность `&amp;`; повторный разбор и вывод должны сохранить тот же документ.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

EzxmlRoundtrip:
    return: int
    run:
        []char: rootName := "note\0"
        []char: idKey := "id\0"
        []char: idValue := "7\0"
        []char: titleName := "title\0"
        []char: titleText := "A & B\0"
        []char: expectedBytes := "<note id=\"7\"><title>A &amp; B</title></note>\0"
        const: @char: expected := @expectedBytes[0]
        document\markup\ezxml\ezxml_t: root := document\markup\ezxml_new(@rootName[0])
        Standard\assert(root != 0)
        Standard\assert(document\markup\ezxml_set_attr(root, @idKey[0], @idValue[0]) = root)
        document\markup\ezxml\ezxml_t: title := document\markup\ezxml_add_child(root, @titleName[0], 0)
        Standard\assert(title != 0)
        Standard\assert(document\markup\ezxml_set_txt(title, @titleText[0]) = title)
        @char: encoded := document\markup\ezxml_toxml(root)
        Standard\assert(encoded != 0 && Standard\strcmp(encoded, expected) = 0)
        document\markup\ezxml\ezxml_t: restored := document\markup\ezxml_parse_str(encoded, Standard\strlen(encoded))
        Standard\assert(restored != 0)
        const: @char: error := document\markup\ezxml_error(restored)
        Standard\assert(error[0] = 0)
        Standard\assert(Standard\strcmp(document\markup\ezxml_attr(restored, @idKey[0]), "7") = 0)
        @char: again := document\markup\ezxml_toxml(restored)
        Standard\assert(again != 0 && Standard\strcmp(again, expected) = 0)
        Standard\puts(again)
        Standard\free(again)
        document\markup\ezxml_free(restored)
        Standard\free(encoded)
        document\markup\ezxml_free(root)
        return: 0
```

Восстановленный атрибут id равен 7, а повторно записанный документ полностью совпадает с ожидаемым XML. Буфер, который парсер использует на месте, освобождаем после дерева.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d40db43917262b03"></a>
## `ezxml_attr`

возвращает значение запрошенного атрибута тега или NULL, если не найдено

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `attr` | `const: @char` | Имя атрибута, значение которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
const char * ezxml_attr ( ezxml_t xml , const char * attr )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ezxml_attr`](../document.lm2#L68295):**

```lm2
document\markup\ezxml\ezxml_attr(input_xml input_attr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает значение запрошенного атрибута тега или NULL, если не найдено

</details>

**Реализация C:** [ezxml.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-76)

Источник: [ezxml.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-75) · [ezxml.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:68287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68287) · [ezxml.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:68287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68287)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_992928b90745f64e"></a>
## `ezxml_child`

возвращает первый дочерний тег (на один уровень глубже) с заданным именем или NULL, если не найден

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `name` | `const: @char` | Имя тега элемента для создания либо поиска. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_child ( ezxml_t xml , const char * name )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_child`](../document.lm2#L68307):**

```lm2
document\markup\ezxml\ezxml_child(input_xml input_name)
```

<a id="worked-capi_992928b90745f64e"></a>
**Пример на LMX · `ezxml_child`**

Соберём входные данные для `ezxml_child` в одном описании метода.

```lm2
ReadEzxmlChild:
    document\markup\ezxml\ezxml_t: xml
    const: @char: name
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_child(xml name)
```

При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [ezxml.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-60)

Источник: [ezxml.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:68299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68299) · [ezxml.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:68299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68299)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_23e3cb58bf89e52b"></a>
## `ezxml_cut`

удаляет тег вместе с его подтегами, не освобождая его memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_cut ( ezxml_t xml )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_cut`](../document.lm2#L68241):**

```lm2
document\markup\ezxml\ezxml_cut(input_xml)
```

<a id="worked-capi_23e3cb58bf89e52b"></a>
**Пример на LMX · `ezxml_cut`**

Соберём входные данные для `ezxml_cut` в одном описании метода.

```lm2
ReadEzxmlCut:
    document\markup\ezxml\ezxml_t: xml
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_cut(xml)
```

При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [ezxml.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-966)

Источник: [ezxml.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-965) · [ezxml.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:68235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68235) · [ezxml.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:68235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68235)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_faee904cba24c597"></a>
## `ezxml_error`

возвращает сообщение об ошибке parser или пустую string, если ее нет

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |

**Тип результата LMX:** `const: @char`.

```c
const char * ezxml_error ( ezxml_t xml )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ezxml_error`](../document.lm2#L68251):**

```lm2
document\markup\ezxml\ezxml_error(input_xml)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть сообщение об ошибке parser или пустую string, если ее нет

</details>

**Реализация C:** [ezxml.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-827)

Источник: [ezxml.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-826) · [ezxml.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:68245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68245) · [ezxml.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:68245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_29727c81456c35c2"></a>
## `ezxml_free`

освобождает memory, выделенную для structure ezxml

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |

```c
void ezxml_free ( ezxml_t xml )
```

**Нативный результат:** `void`.

**Форма вызова [`ezxml_free`](../document.lm2#L68270):**

```lm2
document\markup\ezxml\ezxml_free(input_xml)
```

<details>
<summary>Подробности из документации библиотеки</summary>

освободить memory, выделенную для structure ezxml

</details>

**Реализация C:** [ezxml.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-784)

Источник: [ezxml.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-783) · [ezxml.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:68265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68265) · [ezxml.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:68265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68265)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e15635c914c8e95e"></a>
## `ezxml_get`

Обходит структуру ezxml для получения определенного вложенного тега. Принимает список имен и index тегов переменной длины. Список argument должен завершаться либо index -1, либо именем пустого строкового тега. Пример: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); . Возвращает название третьей книги на первой полке библиотеки. Возвращает NULL, если не найдено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_get ( ezxml_t xml , ... )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова `ezxml_get`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [ezxml.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-111)

Источник: [ezxml.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-96) · [Описание LMX: documents_ezxml.lmx:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=ru#line-48) · [ezxml.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-102) · [Описание LMX: documents_ezxml.lmx:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=ru#line-48)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e808c9fb7010b0a3"></a>
## `ezxml_idx`

Возвращает N-й тег с тем же именем в том же разделе на той же глубине или NULL, если он не найден. index 0 возвращает указанный тег.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `idx` | `int` | Индекс вхождения среди соседних элементов одного имени, начиная с нуля. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_idx ( ezxml_t xml , int idx )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_idx`](../document.lm2#L68392):**

```lm2
document\markup\ezxml\ezxml_idx(input_xml input_idx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает N-й тег с тем же именем в том же подразделе или NULL, если не найден

</details>

**Реализация C:** [ezxml.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-69)

Источник: [ezxml.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-67) · [ezxml.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:68383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68383) · [ezxml.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:68383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68383)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_6f2046823b043242"></a>
## `ezxml_insert`

вставляет существующий тег в structure ezxml

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `dest` | `ezxml_t` | Родительский узел, под который вставляется существующий узел XML. † |
| `off` | `size_t` | Байтовое смещение в тексте родителя, в котором вставляется дочерний элемент. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_insert ( ezxml_t xml , ezxml_t dest , size_t off )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_insert`](../document.lm2#L68378):**

```lm2
document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
```

**Реализация C:** [ezxml.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-849)

Источник: [ezxml.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-848) · [ezxml.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:68368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68368) · [ezxml.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:68368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68368)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_9bc2d779acaa09fb"></a>
## `ezxml_new`

возвращает новую пустую structure ezxml с заданным именем корневого тега

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя тега элемента для создания либо поиска. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_new ( const char * name )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_new`](../document.lm2#L68220):**

```lm2
document\markup\ezxml\ezxml_new(input_name)
```

**Реализация C:** [ezxml.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-834)

Источник: [ezxml.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-833) · [ezxml.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:68214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68214) · [ezxml.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:68214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68214)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e05c0ef009c8dde9"></a>
## `ezxml_parse_fd`

Обертка для ezxml_parse_str(), принимающая file descriptor. Первые попытки сопоставить файл с memory. В противном случае файл считывается в memory. Возвращает NULL в случае сбоя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Открытый системный файловый дескриптор с входом XML. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_parse_fd ( int fd )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_parse_fd`](../document.lm2#L68282):**

```lm2
document\markup\ezxml\ezxml_parse_fd(input_fd)
```

**Реализация C:** [ezxml.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-626)

Источник: [ezxml.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-623) · [ezxml.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:68275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68275) · [ezxml.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:68275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_465a455d60beba97"></a>
## `ezxml_parse_file`

оболочка для ezxml_parse_fd(), которая принимает имя файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const: @char` | Путь файла XML-документа для чтения. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_parse_file ( const char * file )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_parse_file`](../document.lm2#L68210):**

```lm2
document\markup\ezxml\ezxml_parse_file(input_file)
```

<a id="worked-capi_465a455d60beba97"></a>
**Пример на LMX · `ezxml_parse_file`**

Соберём входные данные для `ezxml_parse_file` в одном описании метода.

```lm2
ReadEzxmlParseFile:
    const: @char: file
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_parse_file(file)
```

При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

оболочка для ezxml_parse_fd, принимающая имя файла

</details>

**Реализация C:** [ezxml.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-656)

Источник: [ezxml.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-655) · [ezxml.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:68204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68204) · [ezxml.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:68204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_1db9d26b8a0fa878"></a>
## `ezxml_parse_fp`

Обертка для ezxml_parse_str(), принимающая файловый stream. Считывает весь stream в memory, а затем анализирует его. Для файлов XML используйте ezxml_parse_file() или ezxml_parse_fd().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_parse_fp ( FILE * fp )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_parse_fp`](../document.lm2#L68432):**

```lm2
document\markup\ezxml\ezxml_parse_fp(input_fp)
```

**Реализация C:** [ezxml.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-605)

Источник: [ezxml.c:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-602) · [ezxml.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:68425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68425) · [ezxml.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:68425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68425)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_fda3a8e750816438"></a>
## `ezxml_parse_str`

Учитывая string данных XML и ее длину, анализирует ее и создает structure ezxml. Для повышения эффективности изменяет данные, добавляя нулевые терминаторы и декодируя последовательности амперсандов. Если вы этого не хотите, скопируйте данные и передайте копию. Возвращает NULL в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | Изменяемый входной буфер XML, используемый разборщиком и строками полученных узлов. † |
| `len` | `size_t` | Число входных байтов XML в переданном буфере. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_parse_str ( char * s , size_t len )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_parse_str`](../document.lm2#L68420):**

```lm2
document\markup\ezxml\ezxml_parse_str(input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

проанализировать данную string XML и вернуть structure ezxml

</details>

**Реализация C:** [ezxml.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-470)

Источник: [ezxml.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-469) · [ezxml.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:68410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68410) · [ezxml.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:68410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68410)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_98090be0e798bf9f"></a>
## `ezxml_pi`

возвращает завершенный array инструкций обработки NULL для заданной цели

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `target` | `const: @char` | Имя цели инструкции обработки, инструкции которой запрашиваются. † |

**Тип результата LMX:** `const: @@char`.

```c
const char * * ezxml_pi ( ezxml_t xml , const char * target )
```

**Нативный результат:** `const char * *`.

**Форма вызова [`ezxml_pi`](../document.lm2#L68319):**

```lm2
document\markup\ezxml\ezxml_pi(input_xml input_target)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает array инструкций обработки с нулевым завершением для заданной цели

</details>

**Реализация C:** [ezxml.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-124)

Источник: [ezxml.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-122) · [ezxml.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:68311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68311) · [ezxml.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:68311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68311)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_de5b4a1fa60dd301"></a>
## `ezxml_set_attr`

Устанавливает данный атрибут тега или добавляет новый атрибут, если он не найден. Значение NULL удалит указанный атрибут. Возвращает указанный тег.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `name` | `const: @char` | Имя устанавливаемого либо удаляемого атрибута. † |
| `value` | `const: @char` | Текстовое значение атрибута либо ноль для его удаления. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_set_attr`](../document.lm2#L68347):**

```lm2
document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
```

**Реализация C:** [ezxml.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-918)

Источник: [ezxml.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-916) · [ezxml.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:68336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68336) · [ezxml.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:68336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_bbe2b58e6c125af7"></a>
## `ezxml_set_flag`

устанавливает flag для данного тега и возвращает тег

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `flag` | `short` | Учётные флаги узла, управляющие владением памятью имени и текста. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_set_flag ( ezxml_t xml , short flag )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_set_flag`](../document.lm2#L68405):**

```lm2
document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
```

**Реализация C:** [ezxml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-959)

Источник: [ezxml.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-958) · [ezxml.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:68397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68397) · [ezxml.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:68397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68397)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_d1e703225cac16c7"></a>
## `ezxml_set_txt`

устанавливает символьное содержимое для данного тега и возвращает тег

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `txt` | `const: @char` | Символьное содержимое, назначаемое элементу. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_set_txt`](../document.lm2#L68331):**

```lm2
document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
```

**Реализация C:** [ezxml.c:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-907)

Источник: [ezxml.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-906) · [ezxml.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:68323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68323) · [ezxml.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:68323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68323)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_3f78ca0b18a71760"></a>
## `ezxml_toxml`

Преобразует structure ezxml обратно в xml. Возвращает string данных XML, которую необходимо освободить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |

**Тип результата LMX:** `@char`.

```c
char * ezxml_toxml ( ezxml_t xml )
```

**Нативный результат:** `char *`.

**Форма вызова [`ezxml_toxml`](../document.lm2#L68261):**

```lm2
document\markup\ezxml\ezxml_toxml(input_xml)
```

**Реализация C:** [ezxml.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-745)

Источник: [ezxml.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-743) · [ezxml.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:68255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68255) · [ezxml.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:68255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68255)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)
