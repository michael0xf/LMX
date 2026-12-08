# extras:tiny_regex_c — method reference

Pinned source version: `pinned upstream HEAD`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression source text to compile or match against the input. † |

**LMX result type:** `re_t`.

```c
re_t re_compile ( const char * pattern )
```

Compile regex string pattern to a regex_t-array.

**Native result:** `re_t`.

**Call shape [`re_compile`](../text.lm2#L9574):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-109)

Source: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_compile](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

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

Find matches of the txt pattern inside text (will compile automatically first).

Public functions:

**Native result:** `int`.

**Call shape [`re_match`](../text.lm2#L9589):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-73)

Source: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57) · [re.h:58](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_match](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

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

Find matches of the compiled pattern inside text.

**Native result:** `int`.

**Call shape [`re_matchp`](../text.lm2#L9604):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-78)

Source: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_matchp](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)
