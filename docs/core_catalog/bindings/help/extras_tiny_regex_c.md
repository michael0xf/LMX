# extras:tiny_regex_c — method reference

Pinned source version: `pinned upstream HEAD`. License: Unlicense.

<a id="example"></a>
## LMX example · `re_match`

Find a run of one or more letters a in `caaab`. Supply C strings `a+` and `caaab`, plus space for the match length.

```lm2
FindRun:
    const_char_ptr: pattern
    const_char_ptr: subject
    @int: matchLength
    return: int
    run:
        return: text\tiny_regex_c\re_match(pattern subject matchLength)
```

The function returns offset 1 and stores length 3 in `matchLength`. The matched text is `aaa`.

[`re_match`](#method-capi_25f09bf8f4ed9160)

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
| `pattern` | `const_char_ptr` | Regular-expression source text to compile or match against the input. † |

**LMX result type:** `re_t`.

```c
re_t re_compile ( const char * pattern )
```

**Native result:** `re_t`.

**Call shape [`re_compile`](../text.lm2#L9574):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

**C implementation:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-109)

Source: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_compile](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

Find matches of the txt pattern inside text (will compile automatically first).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression source text to compile or match against the input. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |
| `matchlength` | `@int` | Receives the length in bytes of the matched input substring. † |

**LMX result type:** `int`.

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

**Native result:** `int`.

**Call shape [`re_match`](../text.lm2#L9589):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

<details>
<summary>Details from the library documentation</summary>

Public functions:

</details>

**C implementation:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-73)

Source: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57) · [re.h:58](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_match](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

Find matches of the compiled pattern inside text.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `re_t` | Previously compiled regular-expression instruction array to execute. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |
| `matchlength` | `@int` | Receives the length in bytes of the matched input substring. † |

**LMX result type:** `int`.

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

**Native result:** `int`.

**Call shape [`re_matchp`](../text.lm2#L9604):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

**C implementation:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-78)

Source: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_matchp](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)
