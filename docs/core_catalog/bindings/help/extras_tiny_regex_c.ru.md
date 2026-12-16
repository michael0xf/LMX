# extras:tiny_regex_c — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `re_match`

Найдём одно или несколько подряд идущих `a` в строке `caaab`. Передадим две строки C, `a+` и `caaab`, и место под длину совпадения.

```lm2
FindRun:
    const: pattern :@char
    const: subject :@char
    matchLength :@int
    return: int
    run:
        return: text.tiny_regex_c\re_match(pattern subject matchLength)
```

Функция возвращает смещение 1 и записывает в `matchLength` длину 3. Искомый участок — `aaa`.

[`re_match`](#method-capi_25f09bf8f4ed9160)

## Практические примеры

- [Найти цену в строке](#scenario-data_regex_extract_price)
- [Проверить несколько кодов одним шаблоном](#scenario-data_regex_reuse_pattern)

## Примеры вызовов

[`re_compile`](#worked-capi_857e86208a906625) · [`re_match`](#worked-capi_25f09bf8f4ed9160) · [`re_matchp`](#worked-capi_c96d28a23380a292)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

Скомпилируйте шаблон string регулярного выражения в array regex_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Исходный текст регулярного выражения для компиляции либо сопоставления с входом. † |

**Тип результата LMX:** `re_t`.

```c
re_t re_compile ( const char * pattern )
```

**Нативный результат:** `re_t`.

**Форма вызова [`re_compile`](../text.lm2#L9339):**

```lm2
text.tiny_regex_c\re_compile(input_pattern)
```

<a id="worked-capi_857e86208a906625"></a>
**Пример на LMX · `re_compile`**

digits — C string [0-9]+. Этот pattern принадлежит поддерживаемому tiny-regex-c подмножеству.

```lm2
digits :[]char "[0-9]+\0"
text.tiny_regex_c\re_compile(@digits[0])
```

Результат использует static storage library: его не освобождают. Следующий re_compile или re_match перезаписывает этот compiled pattern; re_matchp должен использовать его раньше.

**Реализация C:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-109)

Источник: [re.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-49) · [LMX adapter: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9333) · [re.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-50) · [LMX adapter: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9333)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Исходный текст регулярного выражения для компиляции либо сопоставления с входом. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `matchlength` | `@int` | Принимает длину совпавшей входной подстроки в байтах. † |

**Тип результата LMX:** `int`.

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

**Нативный результат:** `int`.

**Форма вызова [`re_match`](../text.lm2#L9353):**

```lm2
text.tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

<a id="worked-capi_25f09bf8f4ed9160"></a>
**Пример на LMX · `re_match`**

whole — C string ^[0-9]+$; text по-прежнему moon42; length — writable int pointer.

```lm2
whole :[]char "^[0-9]+$\0"
sourceText :[]char "moon42\0"
length :int 0
text.tiny_regex_c\re_match(@whole[0] @sourceText[0] @length)
```

Здесь результат — отсутствие совпадения: anchors ^ и $ требуют начала и конца строки. Для text = 42 этот вопрос имел бы другой ответ.

<details>
<summary>Подробности из документации библиотеки</summary>

Публичные function:

</details>

**Реализация C:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-73)

Источник: [re.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-72) · [re.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-57) · [LMX adapter: text.lm2:9344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9344) · [re.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-58) · [LMX adapter: text.lm2:9344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9344)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="scenario-data_regex_extract_price"></a>
**Найти цену в строке**

Регулярное выражение задаёт одну или несколько цифр, точку и ровно две цифры после неё. Поиск возвращает начало совпадения и записывает его длину в отдельную переменную.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

RegexExtractPrice:
    return: int
    run:
        []char:
            pricePattern := "[0-9]+\\.[0-9][0-9]\0"
            inputBytes := "price: 12.50 EUR\0"
        const: input :@char @inputBytes[0]
        int:
            length := 0
            offset := text.re_match(@pricePattern[0], input, @length)
        Standard\assert(offset = 7 && length = 5)
        Standard\assert(Standard\memcmp(@inputBytes[offset], "12.50", length) = 0)
        Standard\assert(Standard\memcmp(@inputBytes[offset] "12.50" length) = 0)
        Standard\puts("price: 12.50")
        return: 0
```

В строке price: 12.50 EUR совпадение начинается с байта 7 и занимает 5 байт. Печатаем только найденный фрагмент: price: 12.50.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

Найдите совпадения скомпилированного шаблона внутри текста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `re_t` | Ранее скомпилированный массив инструкций регулярного выражения для выполнения. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `matchlength` | `@int` | Принимает длину совпавшей входной подстроки в байтах. † |

**Тип результата LMX:** `int`.

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

**Нативный результат:** `int`.

**Форма вызова [`re_matchp`](../text.lm2#L9368):**

```lm2
text.tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

<a id="worked-capi_c96d28a23380a292"></a>
**Пример на LMX · `re_matchp`**

compiled получен из [0-9]+; после этого re_compile и re_match ещё не вызывались. text — C string moon42; length указывает на writable int.

```lm2
digits :[]char "[0-9]+\0"
compiled :text.tiny_regex_c\re_t text.tiny_regex_c\re_compile(@digits[0])
sourceText :[]char "moon42\0"
length :int 0
text.tiny_regex_c\re_matchp(compiled @sourceText[0] @length)
```

Совпадение начинается с offset 4 и имеет length 2. Успешный search не утверждает, что вся строка состоит из цифр.

**Реализация C:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-78)

Источник: [re.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-53) · [LMX adapter: text.lm2:9358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9358) · [re.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-54) · [LMX adapter: text.lm2:9358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9358)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="scenario-data_regex_reuse_pattern"></a>
**Проверить несколько кодов одним шаблоном**

Один раз подготовим шаблон кода из двух заглавных букв, дефиса и трёх цифр. Начало и конец строки включены в условие, поэтому лишний суффикс тоже считается ошибкой.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

RegexReusePattern:
    return: int
    run:
        []char:
            codePattern := "^[A-Z][A-Z]-[0-9][0-9][0-9]$\0"
            firstCode := "AB-123\0"
            secondCode := "ZX-009\0"
            lowercaseCode := "ab-123\0"
            extendedCode := "AB-123x\0"
        pattern :text.tiny_regex_c\re_t text.re_compile(@codePattern[0])
        length :int 0
        Standard\assert(pattern != 0)
        Standard\assert(text.re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
        Standard\assert(text.re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
        Standard\assert(text.re_matchp(pattern, @lowercaseCode[0], @length) = -1)
        Standard\assert(text.re_matchp(pattern, @extendedCode[0], @length) = -1)
        Standard\puts("codes: 2 accepted, 2 rejected")
        return: 0
```

Коды AB-123 и ZX-009 проходят, ab-123 и AB-123x — нет. Используется один подготовленный шаблон tiny-regex-c; отдельного освобождения он не требует.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=ru&ref=main#line-1)
