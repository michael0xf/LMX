# extras:tiny_regex_c — method reference

Pinned source version: `pinned upstream HEAD`. License: Unlicense.

<a id="example"></a>
## LMX example · `re_match`

Find a run of one or more letters a in `caaab`. Supply C strings `a+` and `caaab`, plus space for the match length.

```lm2
FindRun:
    const: @char: pattern
    const: @char: subject
    @int: matchLength
    return: int
    run:
        return: text\tiny_regex_c\re_match(pattern subject matchLength)
```

The function returns offset 1 and stores length 3 in `matchLength`. The matched text is `aaa`.

[`re_match`](#method-capi_25f09bf8f4ed9160)

## Practical examples

- [Extract a price from text](#scenario-data_regex_extract_price)
- [Validate several codes with one pattern](#scenario-data_regex_reuse_pattern)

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

**Call shape [`re_compile`](../text.lm2#L9584):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

**C implementation:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-109)

Source: [re.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-49) · [LMX adapter: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9578) · [re.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-50) · [LMX adapter: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9578)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [C source: re.h:50 (tiny_regex_c: re_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-50) · [LMX adapter: text.lm2:9578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9578)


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

**Call shape [`re_match`](../text.lm2#L9598):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

<details>
<summary>Details from the library documentation</summary>

Public functions:

</details>

**C implementation:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-73)

Source: [re.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-72) · [re.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-57) · [LMX adapter: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9589) · [re.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-58) · [LMX adapter: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9589)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [C source: re.h:58 (tiny_regex_c: re_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-58) · [LMX adapter: text.lm2:9589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9589)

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

**Call shape [`re_matchp`](../text.lm2#L9613):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

**C implementation:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-78)

Source: [re.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-53) · [LMX adapter: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9603) · [re.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-54) · [LMX adapter: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9603)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [C source: re.h:54 (tiny_regex_c: re_matchp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=en#line-54) · [LMX adapter: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9603)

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

AB-123 and ZX-009 pass; ab-123 and AB-123x fail. All calls reuse the tiny-regex-c compiled pattern, which requires no separate deallocation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=en&ref=main#line-1)
