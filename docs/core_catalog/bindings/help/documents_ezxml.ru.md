# documents:ezxml — справка по методам

Закреплённая версия исходников: `0.8.6`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `ezxml_attr`

Найдём атрибут `id` у элемента `<root/>`. Передадим имя как строку C. В документе нет значений атрибутов по умолчанию.

```lm2
OptionalIdentifier:
    document\markup\ezxml\ezxml_t: root
    const_char_ptr: attribute
    return: const_char_ptr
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
| `name` | `const_char_ptr` | Имя тега элемента для создания либо поиска. † |
| `off` | `size_t` | Байтовое смещение в тексте родителя, в котором вставляется дочерний элемент. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_add_child`](../document.lm2#L68300):**

```lm2
document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
```

**Реализация C:** [ezxml.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-892)

Источник: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124) · [ezxml.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L126)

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
        []char: rootName "note\0"
        []char: idKey "id\0"
        []char: idValue "7\0"
        []char: titleName "title\0"
        []char: titleText "A & B\0"
        []char: expectedBytes "<note id=\"7\"><title>A &amp; B</title></note>\0"
        const_char_ptr: expected @expectedBytes[0]
        document\markup\ezxml\ezxml_t: root document\markup\ezxml_new(@rootName[0])
        Standard\assert(root != 0)
        Standard\assert(document\markup\ezxml_set_attr(root, @idKey[0], @idValue[0]) = root)
        document\markup\ezxml\ezxml_t: title document\markup\ezxml_add_child(root, @titleName[0], 0)
        Standard\assert(title != 0)
        Standard\assert(document\markup\ezxml_set_txt(title, @titleText[0]) = title)
        @char: encoded document\markup\ezxml_toxml(root)
        Standard\assert(encoded != 0 && Standard\strcmp(encoded, expected) = 0)
        document\markup\ezxml\ezxml_t: restored document\markup\ezxml_parse_str(encoded, Standard\strlen(encoded))
        Standard\assert(restored != 0)
        const_char_ptr: error document\markup\ezxml_error(restored)
        Standard\assert(error[0] = 0)
        Standard\assert(Standard\strcmp(document\markup\ezxml_attr(restored, @idKey[0]), "7") = 0)
        @char: again document\markup\ezxml_toxml(restored)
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
| `attr` | `const_char_ptr` | Имя атрибута, значение которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * ezxml_attr ( ezxml_t xml , const char * attr )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ezxml_attr`](../document.lm2#L68232):**

```lm2
document\markup\ezxml\ezxml_attr(input_xml input_attr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает значение запрошенного атрибута тега или NULL, если не найдено

</details>

**Реализация C:** [ezxml.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-76)

Источник: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93) · [ezxml.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L94)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_992928b90745f64e"></a>
## `ezxml_child`

возвращает первый дочерний тег (на один уровень глубже) с заданным именем или NULL, если не найден

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `name` | `const_char_ptr` | Имя тега элемента для создания либо поиска. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_child ( ezxml_t xml , const char * name )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_child`](../document.lm2#L68244):**

```lm2
document\markup\ezxml\ezxml_child(input_xml input_name)
```

<a id="worked-capi_992928b90745f64e"></a>
**Пример на LMX · `ezxml_child`**

Соберём входные данные для `ezxml_child` в одном описании метода.

```lm2
ReadEzxmlChild:
    document\markup\ezxml\ezxml_t: xml
    const_char_ptr: name
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_child(xml name)
```

При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [ezxml.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-60)

Источник: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)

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

**Форма вызова [`ezxml_cut`](../document.lm2#L68178):**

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

Источник: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150) · [ezxml.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L151)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_faee904cba24c597"></a>
## `ezxml_error`

возвращает сообщение об ошибке parser или пустую string, если ее нет

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * ezxml_error ( ezxml_t xml )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ezxml_error`](../document.lm2#L68188):**

```lm2
document\markup\ezxml\ezxml_error(input_xml)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть сообщение об ошибке parser или пустую string, если ее нет

</details>

**Реализация C:** [ezxml.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-827)

Источник: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115) · [ezxml.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L116)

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

**Форма вызова [`ezxml_free`](../document.lm2#L68207):**

```lm2
document\markup\ezxml\ezxml_free(input_xml)
```

<details>
<summary>Подробности из документации библиотеки</summary>

освободить memory, выделенную для structure ezxml

</details>

**Реализация C:** [ezxml.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-784)

Источник: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112) · [ezxml.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L113)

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

Источник: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)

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

**Форма вызова [`ezxml_idx`](../document.lm2#L68329):**

```lm2
document\markup\ezxml\ezxml_idx(input_xml input_idx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает N-й тег с тем же именем в том же подразделе или NULL, если не найден

</details>

**Реализация C:** [ezxml.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-69)

Источник: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83) · [ezxml.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L85)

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

**Форма вызова [`ezxml_insert`](../document.lm2#L68315):**

```lm2
document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
```

**Реализация C:** [ezxml.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-849)

Источник: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153) · [ezxml.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L154)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_9bc2d779acaa09fb"></a>
## `ezxml_new`

возвращает новую пустую structure ezxml с заданным именем корневого тега

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя тега элемента для создания либо поиска. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_new ( const char * name )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_new`](../document.lm2#L68157):**

```lm2
document\markup\ezxml\ezxml_new(input_name)
```

**Реализация C:** [ezxml.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-834)

Источник: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118) · [ezxml.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L119)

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

**Форма вызова [`ezxml_parse_fd`](../document.lm2#L68219):**

```lm2
document\markup\ezxml\ezxml_parse_fd(input_fd)
```

**Реализация C:** [ezxml.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-626)

Источник: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62) · [ezxml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L65)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_465a455d60beba97"></a>
## `ezxml_parse_file`

оболочка для ezxml_parse_fd(), которая принимает имя файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const_char_ptr` | Путь файла XML-документа для чтения. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_parse_file ( const char * file )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_parse_file`](../document.lm2#L68147):**

```lm2
document\markup\ezxml\ezxml_parse_file(input_file)
```

<a id="worked-capi_465a455d60beba97"></a>
**Пример на LMX · `ezxml_parse_file`**

Соберём входные данные для `ezxml_parse_file` в одном описании метода.

```lm2
ReadEzxmlParseFile:
    const_char_ptr: file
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

Источник: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67) · [ezxml.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L68)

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

**Форма вызова [`ezxml_parse_fp`](../document.lm2#L68369):**

```lm2
document\markup\ezxml\ezxml_parse_fp(input_fp)
```

**Реализация C:** [ezxml.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-605)

Источник: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70) · [ezxml.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L73)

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

**Форма вызова [`ezxml_parse_str`](../document.lm2#L68357):**

```lm2
document\markup\ezxml\ezxml_parse_str(input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

проанализировать данную string XML и вернуть structure ezxml

</details>

**Реализация C:** [ezxml.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-470)

Источник: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56) · [ezxml.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L60)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_98090be0e798bf9f"></a>
## `ezxml_pi`

возвращает завершенный array инструкций обработки NULL для заданной цели

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `target` | `const_char_ptr` | Имя цели инструкции обработки, инструкции которой запрашиваются. † |

**Тип результата LMX:** `const_char_ptr_ptr`.

```c
const char * * ezxml_pi ( ezxml_t xml , const char * target )
```

**Нативный результат:** `const char * *`.

**Форма вызова [`ezxml_pi`](../document.lm2#L68256):**

```lm2
document\markup\ezxml\ezxml_pi(input_xml input_target)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает array инструкций обработки с нулевым завершением для заданной цели

</details>

**Реализация C:** [ezxml.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-124)

Источник: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108) · [ezxml.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_de5b4a1fa60dd301"></a>
## `ezxml_set_attr`

Устанавливает данный атрибут тега или добавляет новый атрибут, если он не найден. Значение NULL удалит указанный атрибут. Возвращает указанный тег.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `name` | `const_char_ptr` | Имя устанавливаемого либо удаляемого атрибута. † |
| `value` | `const_char_ptr` | Текстовое значение атрибута либо ноль для его удаления. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_set_attr`](../document.lm2#L68284):**

```lm2
document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
```

**Реализация C:** [ezxml.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-918)

Источник: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139) · [ezxml.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L141)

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

**Форма вызова [`ezxml_set_flag`](../document.lm2#L68342):**

```lm2
document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
```

**Реализация C:** [ezxml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-959)

Источник: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147) · [ezxml.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L148)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_d1e703225cac16c7"></a>
## `ezxml_set_txt`

устанавливает символьное содержимое для данного тега и возвращает тег

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xml` | `ezxml_t` | Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей. † |
| `txt` | `const_char_ptr` | Символьное содержимое, назначаемое элементу. † |

**Тип результата LMX:** `ezxml_t`.

```c
ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )
```

**Нативный результат:** `ezxml_t`.

**Форма вызова [`ezxml_set_txt`](../document.lm2#L68268):**

```lm2
document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
```

**Реализация C:** [ezxml.c:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-907)

Источник: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132) · [ezxml.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L133)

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

**Форма вызова [`ezxml_toxml`](../document.lm2#L68198):**

```lm2
document\markup\ezxml\ezxml_toxml(input_xml)
```

**Реализация C:** [ezxml.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-745)

Источник: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104) · [ezxml.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L106)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)
