# extras:tiny_regex_c — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `re_match`

Найдём одно или несколько подряд идущих `a` в строке `caaab`. Передадим две строки C, `a+` и `caaab`, и место под длину совпадения.

```lm2
FindRun:
    const: @char: pattern
    const: @char: subject
    @int: matchLength
    return: int
    run:
        return: text\tiny_regex_c\re_match(pattern subject matchLength)
```

Функция возвращает смещение 1 и записывает в `matchLength` длину 3. Искомый участок — `aaa`.

[`re_match`](#method-capi_25f09bf8f4ed9160)

## Практические примеры

- [Найти цену в строке](#scenario-data_regex_extract_price)
- [Проверить несколько кодов одним шаблоном](#scenario-data_regex_reuse_pattern)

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

**Форма вызова [`re_compile`](../text.lm2#L9584):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

**Реализация C:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-109)

Источник: [re.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-49) · [Адаптер LMX: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9578) · [re.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-50) · [Адаптер LMX: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9578)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Исходник C: re.h:50 (tiny_regex_c: re_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-50) · [Адаптер LMX: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9578)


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

**Форма вызова [`re_match`](../text.lm2#L9598):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Публичные function:

</details>

**Реализация C:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-73)

Источник: [re.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-72) · [re.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-57) · [Адаптер LMX: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9589) · [re.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-58) · [Адаптер LMX: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9589)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Исходник C: re.h:58 (tiny_regex_c: re_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-58) · [Адаптер LMX: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9589)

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
        const: @char: input := @inputBytes[0]
        int:
            length := 0
            offset := text\re_match(@pricePattern[0], input, @length)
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

**Форма вызова [`re_matchp`](../text.lm2#L9613):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

**Реализация C:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-78)

Источник: [re.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9603) · [re.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-54) · [Адаптер LMX: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9603)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Исходник C: re.h:54 (tiny_regex_c: re_matchp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-54) · [Адаптер LMX: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9603)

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
        text\tiny_regex_c\re_t: pattern := text\re_compile(@codePattern[0])
        int: length := 0
        Standard\assert(pattern != 0)
        Standard\assert(text\re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
        Standard\assert(text\re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
        Standard\assert(text\re_matchp(pattern, @lowercaseCode[0], @length) = -1)
        Standard\assert(text\re_matchp(pattern, @extendedCode[0], @length) = -1)
        Standard\puts("codes: 2 accepted, 2 rejected")
        return: 0
```

Коды AB-123 и ZX-009 проходят, ab-123 и AB-123x — нет. Используется один подготовленный шаблон tiny-regex-c; отдельного освобождения он не требует.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=ru&ref=main#line-1)
