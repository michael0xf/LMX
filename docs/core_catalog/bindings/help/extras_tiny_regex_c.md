# extras:tiny_regex_c — method reference

Pinned source version: `pinned upstream HEAD`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pattern` | `const char *` | Parameter of the source C declaration. |

```c
re_t re_compile ( const char * pattern )
```

Compile regex string pattern to a regex_t-array.

**Native result:** `re_t`.

**Call shape:**

```lm2
text\tiny_regex_c\re_compile(pattern := input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pattern` | `const char *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `matchlength` | `int *` | Parameter of the source C declaration. |

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

Find matches of the txt pattern inside text (will compile automatically first).

Public functions:

**Native result:** `int`.

**Call shape:**

```lm2
text\tiny_regex_c\re_match(pattern := input_pattern; text := input_text; matchlength := input_matchlength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57) · [re.h:58](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pattern` | `re_t` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `matchlength` | `int *` | Parameter of the source C declaration. |

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

Find matches of the compiled pattern inside text.

**Native result:** `int`.

**Call shape:**

```lm2
text\tiny_regex_c\re_matchp(pattern := input_pattern; text := input_text; matchlength := input_matchlength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)
