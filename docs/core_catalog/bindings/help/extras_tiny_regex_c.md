# extras:tiny_regex_c — method reference

Pinned source version: `pinned upstream HEAD`. License: Unlicense.

<a id="example"></a>
## LMX example · `re_match`

Find a run of one or more letters a in `caaab`. Supply C strings `a+` and `caaab`, plus space for the match length.

```lm2
FindRun:
    const: pattern :@char
    const: subject :@char
    matchLength :@int
    return: int
    run:
        return: text.tiny_regex_c\re_match(pattern subject matchLength)
```

The function returns offset 1 and stores length 3 in `matchLength`. The matched text is `aaa`.

[`re_match`](#method-capi_25f09bf8f4ed9160)

## Practical examples

- [Extract a price from text](#scenario-data_regex_extract_price)
- [Validate several codes with one pattern](#scenario-data_regex_reuse_pattern)

## Function examples

[`re_compile`](#worked-capi_857e86208a906625) · [`re_match`](#worked-capi_25f09bf8f4ed9160) · [`re_matchp`](#worked-capi_c96d28a23380a292)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

Compile regex string pattern to a regex_t-array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression source text to compile or match against the input. † |

**LMX result type:** `re_t`.

```c
re_t re_compile ( const char * pattern )
```

**Native result:** `re_t`.

**Call shape [`re_compile`](../text.lm2#L9338):**

```lm2
text.tiny_regex_c\re_compile(input_pattern)
```

<a id="worked-capi_857e86208a906625"></a>
**LMX example · `re_compile`**

digits is the C string [0-9]+. This pattern belongs to the supported tiny-regex-c subset.

```lm2
digits :[]char "[0-9]+\0"
text.tiny_regex_c\re_compile(@digits[0])
```

The result uses the library’s static storage and must not be freed. The next re_compile or re_match overwrites this compiled pattern; use it with re_matchp beforehand.

**C implementation:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-109)

Source: [re.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-49) · [LMX adapter: text.lm2:9332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9332) · [re.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-50) · [LMX adapter: text.lm2:9332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9332)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

Find matches of the txt pattern inside text (will compile automatically first).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression source text to compile or match against the input. † |
| `text` | `const: @char` | Character data processed by this text operation. † |
| `matchlength` | `@int` | Receives the length in bytes of the matched input substring. † |

**LMX result type:** `int`.

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

**Native result:** `int`.

**Call shape [`re_match`](../text.lm2#L9352):**

```lm2
text.tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

<a id="worked-capi_25f09bf8f4ed9160"></a>
**LMX example · `re_match`**

whole is the C string ^[0-9]+$; text is still moon42; length is a writable int pointer.

```lm2
whole :[]char "^[0-9]+$\0"
sourceText :[]char "moon42\0"
length :int 0
text.tiny_regex_c\re_match(@whole[0] @sourceText[0] @length)
```

This finds no match: the ^ and $ anchors require the beginning and end. With text = 42 the same question would have a different answer.

<details>
<summary>Details from the library documentation</summary>

Public functions:

</details>

**C implementation:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-73)

Source: [re.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-72) · [re.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-57) · [LMX adapter: text.lm2:9343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9343) · [re.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-58) · [LMX adapter: text.lm2:9343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9343)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="scenario-data_regex_extract_price"></a>
**Extract a price from text**

The regular expression describes one or more digits, a decimal point and exactly two following digits. Matching returns the starting offset and writes the match length separately.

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
        standard.assert(offset = 7 && length = 5)
        standard.assert(standard.memcmp(@inputBytes[offset], "12.50", length) = 0)
        standard.assert(standard.memcmp(@inputBytes[offset] "12.50" length) = 0)
        standard.puts("price: 12.50")
        return: 0
```

In price: 12.50 EUR, the match starts at byte 7 and spans five bytes. Print only the matched slice: price: 12.50.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.lm3&lang=en&ref=main#line-1)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

Find matches of the compiled pattern inside text.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `re_t` | Previously compiled regular-expression instruction array to execute. † |
| `text` | `const: @char` | Character data processed by this text operation. † |
| `matchlength` | `@int` | Receives the length in bytes of the matched input substring. † |

**LMX result type:** `int`.

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

**Native result:** `int`.

**Call shape [`re_matchp`](../text.lm2#L9367):**

```lm2
text.tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

<a id="worked-capi_c96d28a23380a292"></a>
**LMX example · `re_matchp`**

compiled came from [0-9]+, with no intervening re_compile or re_match. text is the C string moon42; length points to a writable int.

```lm2
digits :[]char "[0-9]+\0"
compiled :text.tiny_regex_c\re_t text.tiny_regex_c\re_compile(@digits[0])
sourceText :[]char "moon42\0"
length :int 0
text.tiny_regex_c\re_matchp(compiled @sourceText[0] @length)
```

The match starts at offset 4 and has length 2. A successful search does not say the entire string consists of digits.

**C implementation:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-78)

Source: [re.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-53) · [LMX adapter: text.lm2:9357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9357) · [re.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-54) · [LMX adapter: text.lm2:9357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9357)

[Explore: How text patterns and parsers recognise structure](../../../../html/read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

<a id="scenario-data_regex_reuse_pattern"></a>
**Validate several codes with one pattern**

Compile a pattern for two uppercase letters, a dash and three digits once. Anchor both ends so that an extra suffix also makes a code invalid.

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
        standard.assert(pattern != 0)
        standard.assert(text.re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
        standard.assert(text.re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
        standard.assert(text.re_matchp(pattern, @lowercaseCode[0], @length) = -1)
        standard.assert(text.re_matchp(pattern, @extendedCode[0], @length) = -1)
        standard.puts("codes: 2 accepted, 2 rejected")
        return: 0
```

AB-123 and ZX-009 pass; ab-123 and AB-123x fail. All calls reuse the tiny-regex-c compiled pattern, which requires no separate deallocation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=en&ref=main#line-1)
