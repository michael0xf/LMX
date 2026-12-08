# documents:tomlc99 — method reference

Pinned source version: `62ce93ceb713`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_9210f89c0c483df3"></a>
## `toml_array_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_at ( const toml_array_t * arr , int idx )
```

... retrieve array or table using index.

**Native result:** `toml_array_t *`.

**Upstream usage excerpt:**

```c

const int n = toml_array_nelem(curarr);
for (int i = 0; i < n; i++) {
  printf("%s", i > 0 ? "," : "");

  if (0 != (arr = toml_array_at(curarr, i))) {
    print_array(arr);
    continue;
  }

  if (0 != (tab = toml_table_at(curarr, i))) {
    print_table(tab);
    continue;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_array_at`](../document.lm2#L23744):**

```lm2
document\config\tomlc99\toml_array_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1956)

Source: [toml.h:102](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L102) · [toml.h:103](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103) · [toml_json.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L168)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103)


<a id="method-capi_77e21fd890345d6b"></a>
## `toml_array_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_in ( const toml_table_t * tab , const char * key )
```

.. retrieve array or table using key.

**Native result:** `toml_array_t *`.

**Upstream usage excerpt:**

```c
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
  } else if (0 != (arr = toml_array_in(curtab, key))) {
    print_array(arr);
  } else if (0 != (tab = toml_table_in(curtab, key))) {
    print_table(tab);
  } else {
    abort();
  }
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_array_in`](../document.lm2#L23863):**

```lm2
document\config\tomlc99\toml_array_in(input_tab input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1906)

Source: [toml.h:120](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L120) · [toml.h:121](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121) · [toml_json.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L129)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121)


<a id="method-capi_9f74ed88731bde31"></a>
## `toml_array_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_array_key ( const toml_array_t * arr )
```

Return the key of an array

**Native result:** `const char *`.

**Call shape [`toml_array_key`](../document.lm2#L24004):**

```lm2
document\config\tomlc99\toml_array_key(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1942)

Source: [toml.h:138](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L138) · [toml.h:139](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)


<a id="method-capi_6bac848a8e56de2f"></a>
## `toml_array_kind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `char`.

```c
TOML_EXTERN char toml_array_kind ( const toml_array_t * arr )
```

Return the array kind: 't'able, 'a'rray, 'v'alue, 'm'ixed

**Native result:** `char`.

**Upstream usage excerpt:**

```c
  }
  printf("]");
}

static void print_array(toml_array_t *curarr) {
  if (toml_array_kind(curarr) == 't') {
    print_table_array(curarr);
    return;
  }

  printf("[");

  const char *raw;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_array_kind`](../document.lm2#L23987):**

```lm2
document\config\tomlc99\toml_array_kind(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1928)

Source: [toml.h:129](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L129) · [toml.h:130](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130) · [toml_json.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_kind](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130)


<a id="method-capi_f17a05b71ce615c8"></a>
## `toml_array_nelem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_array_nelem ( const toml_array_t * arr )
```

... retrieve size of array.

**Native result:** `int`.

**Upstream usage excerpt:**

```c

const char *raw;
toml_array_t *arr;
toml_table_t *tab;

const int n = toml_array_nelem(curarr);
for (int i = 0; i < n; i++) {
  printf("%s", i > 0 ? "," : "");

  if (0 != (arr = toml_array_at(curarr, i))) {
    print_array(arr);
    continue;
  }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_array_nelem`](../document.lm2#L24014):**

```lm2
document\config\tomlc99\toml_array_nelem(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1940)

Source: [toml.h:94](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L94) · [toml.h:95](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95) · [toml_json.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L164)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_nelem](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95)


<a id="method-capi_637e536d5d965baf"></a>
## `toml_array_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `char`.

```c
TOML_EXTERN char toml_array_type ( const toml_array_t * arr )
```

For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

**Native result:** `char`.

**Call shape [`toml_array_type`](../document.lm2#L23994):**

```lm2
document\config\tomlc99\toml_array_type(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1930)

Source: [toml.h:132](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L132) · [toml.h:136](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_type](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)


<a id="method-capi_b4e770b49faa2f07"></a>
## `toml_bool_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_bool_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  printf(",\n");
  free(d.u.s);
  continue;
}

d = toml_bool_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%s,\n", d.u.b ? "true" : "false");
  continue;
}

d = toml_int_at(curarr, i);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_bool_at`](../document.lm2#L23766):**

```lm2
document\config\tomlc99\toml_bool_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2272)

Source: [toml.h:98](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98) · [toml_cat.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_bool_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98)


<a id="method-capi_ea0cd8ac819a0185"></a>
## `toml_bool_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_bool_in ( const toml_table_t * arr , const char * key )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  printf(",\n");
  free(d.u.s);
  continue;
}

d = toml_bool_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %s,\n", key, d.u.b ? "true" : "false");
  continue;
}

d = toml_int_in(curtab, key);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_bool_in`](../document.lm2#L23814):**

```lm2
document\config\tomlc99\toml_bool_in(input_arr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2333)

Source: [toml.h:114](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114) · [toml_cat.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L170)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_bool_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114)


<a id="method-capi_f21c5d51df147b8d"></a>
## `toml_double_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_double_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%" PRId64 ",\n", d.u.i);
  continue;
}

d = toml_double_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%f,\n", d.u.d);
  continue;
}

d = toml_timestamp_at(curarr, i);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_double_at`](../document.lm2#L23772):**

```lm2
document\config\tomlc99\toml_double_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2286)

Source: [toml.h:100](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100) · [toml_cat.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L260)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_double_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100)


<a id="method-capi_730875c89f027077"></a>
## `toml_double_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_double_in ( const toml_table_t * arr , const char * key )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%s = %" PRId64 ",\n", key, d.u.i);
  continue;
}

d = toml_double_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %f,\n", key, d.u.d);
  continue;
}

d = toml_timestamp_in(curtab, key);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_double_in`](../document.lm2#L23820):**

```lm2
document\config\tomlc99\toml_double_in(input_arr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2347)

Source: [toml.h:116](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116) · [toml_cat.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L184)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_double_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116)


<a id="method-capi_7a6fd6cc0cb8d1f7"></a>
## `toml_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

```c
TOML_EXTERN void toml_free ( toml_table_t * tab )
```

Free the table returned by toml_parse() or toml_parse_file(). Once this function is called, any handles accessed through this tab directly or indirectly are no longer valid.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  }

  print_table(tab);
  printf("\n");

  toml_free(tab);
}

int main(int argc, const char *argv[]) {
  int i;
  if (argc == 1) {
    cat(stdin);
  } else {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_free`](../document.lm2#L24058):**

```lm2
document\config\tomlc99\toml_free(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1583)

Source: [toml.h:58](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L58) · [toml.h:62](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62) · [toml_json.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L204)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_free](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62)


<a id="method-capi_4374b2a1f03ccada"></a>
## `toml_int_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_int_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%s,\n", d.u.b ? "true" : "false");
  continue;
}

d = toml_int_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%" PRId64 ",\n", d.u.i);
  continue;
}

d = toml_double_at(curarr, i);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_int_at`](../document.lm2#L23778):**

```lm2
document\config\tomlc99\toml_int_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2279)

Source: [toml.h:99](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99) · [toml_cat.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L253)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_int_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99)


<a id="method-capi_bb64740d2b42fc09"></a>
## `toml_int_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_int_in ( const toml_table_t * arr , const char * key )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%s = %s,\n", key, d.u.b ? "true" : "false");
  continue;
}

d = toml_int_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %" PRId64 ",\n", key, d.u.i);
  continue;
}

d = toml_double_in(curtab, key);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_int_in`](../document.lm2#L23826):**

```lm2
document\config\tomlc99\toml_int_in(input_arr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2340)

Source: [toml.h:115](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115) · [toml_cat.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_int_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115)


<a id="method-capi_59e49fa8ca06d773"></a>
## `toml_key_exists`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_key_exists ( const toml_table_t * tab , const char * key )
```

... returns 1 if key exists in tab, 0 otherwise

**Native result:** `int`.

**Call shape [`toml_key_exists`](../document.lm2#L23851):**

```lm2
document\config\tomlc99\toml_key_exists(input_tab input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1880)

Source: [toml.h:109](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L109) · [toml.h:110](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_key_exists](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)


<a id="method-capi_013ef6d12a9986db"></a>
## `toml_key_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `keyidx` | `int` | Zero-based position of the table key to enumerate. † |

**LMX result type:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_key_in ( const toml_table_t * tab , int keyidx )
```

... retrieve the key in table at keyidx. Return 0 if out of range.

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c
const char *raw;
toml_array_t *arr;
toml_table_t *tab;

printf("{");
for (i = 0; 0 != (key = toml_key_in(curtab, i)); i++) {

  printf("%s\"", i > 0 ? "," : "");
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_key_in`](../document.lm2#L23898):**

```lm2
document\config\tomlc99\toml_key_in(input_tab input_keyidx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1865)

Source: [toml.h:107](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L107) · [toml.h:108](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108) · [toml_json.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L121)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_key_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108)


<a id="method-capi_e9da4580c34079bf"></a>
## `toml_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conf` | `@char` | NUL terminated, please. |
| `errbuf` | `@char` | Destination for an explanatory parsing-error message. † |
| `errbufsz` | `int` | Error-message buffer capacity in bytes. † |

**LMX result type:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_parse ( char * conf , char * errbuf , int errbufsz )
```

Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

**Native result:** `toml_table_t *`.

**Call shape [`toml_parse`](../document.lm2#L23731):**

```lm2
document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1402)

Source: [toml.h:51](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L51) · [toml.h:55](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55) · [toml.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L55)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_parse](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55)


<a id="method-capi_a7e2c8a4373ace87"></a>
## `toml_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `errbuf` | `@char` | Destination for an explanatory parsing-error message. † |
| `errbufsz` | `int` | Error-message buffer capacity in bytes. † |

**LMX result type:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_parse_file ( FILE * fp , char * errbuf , int errbufsz )
```

Parse a file. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

**Native result:** `toml_table_t *`.

**Upstream usage excerpt:**

```c
}

static void cat(FILE *fp) {
  char errbuf[200];

  toml_table_t *tab = toml_parse_file(fp, errbuf, sizeof(errbuf));
  if (!tab) {
    fprintf(stderr, "ERROR: %s\n", errbuf);
    exit(1);
  }

  print_table(tab);
  printf("\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_parse_file`](../document.lm2#L23715):**

```lm2
document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1480)

Source: [toml.h:46](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L46) · [toml.h:49](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49) · [toml_json.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_parse_file](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49)


<a id="method-capi_ac66702396f1ee0a"></a>
## `toml_raw_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_raw_t`.

```c
TOML_EXTERN toml_raw_t toml_raw_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_raw_t`.

**Upstream usage excerpt:**

```c
if (0 != (tab = toml_table_at(curarr, i))) {
  print_table(tab);
  continue;
}

raw = toml_raw_at(curarr, i);
if (raw) {
  print_raw(raw);
  continue;
}

fflush(stdout);
fprintf(stderr, "ERROR: unable to decode value in array\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_raw_at`](../document.lm2#L23802):**

```lm2
document\config\tomlc99\toml_raw_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1924)

Source: [toml.h:167](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167) · [toml_json.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L178)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_raw_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167)


<a id="method-capi_84c69666f59c6af0"></a>
## `toml_raw_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_raw_t`.

```c
TOML_EXTERN toml_raw_t toml_raw_in ( const toml_table_t * tab , const char * key )
```

**Native result:** `toml_raw_t`.

**Upstream usage excerpt:**

```c

printf("%s\"", i > 0 ? "," : "");
print_escape_string(key);
printf("\":");

if (0 != (raw = toml_raw_in(curtab, key))) {
  print_raw(raw);
} else if (0 != (arr = toml_array_in(curtab, key))) {
  print_array(arr);
} else if (0 != (tab = toml_table_in(curtab, key))) {
  print_table(tab);
} else {
  abort();
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_raw_in`](../document.lm2#L23885):**

```lm2
document\config\tomlc99\toml_raw_in(input_tab input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1897)

Source: [toml.h:166](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166) · [toml_json.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_raw_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166)


<a id="method-capi_e50847cc2583c521"></a>
## `toml_rtob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@int` | Receives the parsed Boolean as zero or nonzero. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtob ( toml_raw_t s , int * ret )
```

Raw to boolean

**Native result:** `int`.

**Upstream usage excerpt:**

```c
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_rtob`](../document.lm2#L23939):**

```lm2
document\config\tomlc99\toml_rtob(input_s input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2055)

Source: [toml.c:2054](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2054) · [toml.h:169](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169) · [toml_json.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L83)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtob](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169)


<a id="method-capi_3b2dc3718998dc4e"></a>
## `toml_rtod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@double` | Receives the parsed double-precision real number. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtod ( toml_raw_t s , double * ret )
```

**Native result:** `int`.

**Call shape [`toml_rtod`](../document.lm2#L23910):**

```lm2
document\config\tomlc99\toml_rtod(input_s input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2205)

Source: [toml.h:171](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtod](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)


<a id="method-capi_8568099e3eb2b62c"></a>
## `toml_rtod_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@double` | Receives the parsed double-precision real number. † |
| `buf` | `@char` | Caller-provided temporary text buffer used while converting the real literal. † |
| `buflen` | `int` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtod_ex ( toml_raw_t s , double * ret , char * buf , int buflen )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
  else
    millisec[0] = 0;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_rtod_ex`](../document.lm2#L23926):**

```lm2
document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2146)

Source: [toml.h:172](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172) · [toml_json.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L85)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtod_ex](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172)


<a id="method-capi_aa4ef7b1d4a1edb2"></a>
## `toml_rtoi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@int64_t` | Receives the parsed signed 64-bit integer. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtoi ( toml_raw_t s , int64_t * ret )
```

Raw to integer

**Native result:** `int`.

**Upstream usage excerpt:**

```c
if (0 == toml_rtos(s, &sval)) {
  printf("{\"type\":\"string\",\"value\":\"");
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_rtoi`](../document.lm2#L23952):**

```lm2
document\config\tomlc99\toml_rtoi(input_s input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2073)

Source: [toml.c:2072](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2072) · [toml.h:170](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170) · [toml_json.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L81)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtoi](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170)


<a id="method-capi_67f34b1f9c2c77e8"></a>
## `toml_rtos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@@char` | Receives an allocated decoded string, with escapes interpreted. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtos ( toml_raw_t s , char * * ret )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
int bval;
double dval;
toml_timestamp_t ts;
char dbuf[100];

if (0 == toml_rtos(s, &sval)) {
  printf("{\"type\":\"string\",\"value\":\"");
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_rtos`](../document.lm2#L23964):**

```lm2
document\config\tomlc99\toml_rtos(input_s input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2210)

Source: [toml.h:168](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168) · [toml_json.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtos](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168)


<a id="method-capi_27222b4a885694a1"></a>
## `toml_rtots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@toml_timestamp_t` | Receives the parsed date/time components and any time-zone offset. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtots ( toml_raw_t s , toml_timestamp_t * ret )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
  else
    millisec[0] = 0;
  if (ts.year && ts.hour) {
    printf("{\"type\":\"%s\",\"value\":\"%04d-%02d-%02dT%02d:%02d:%02d%"
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_rtots`](../document.lm2#L23976):**

```lm2
document\config\tomlc99\toml_rtots(input_s input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1966)

Source: [toml.h:173](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173) · [toml_json.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L87)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtots](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173)


<a id="method-capi_6addb3a4df304d5a"></a>
## `toml_set_memutil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xxmalloc` | `allocator` | Custom allocation callback used for parsed TOML storage. † |
| `xxfree` | `toml_set_memutil_xxfree_callback` | Custom deallocation callback matching the configured allocator. † |

```c
TOML_EXTERN void toml_set_memutil ( void * ( * xxmalloc ) ( size_t ) , void ( * xxfree ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`toml_set_memutil`](../document.lm2#L23671):**

```lm2
document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-41)

Source: [toml.h:158](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_set_memutil](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)


<a id="method-capi_01b0211771c2d7b3"></a>
## `toml_string_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_at ( const toml_array_t * arr , int idx )
```

... retrieve values using index.

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("},\n");
  continue;
}

d = toml_string_at(curarr, i);
if (d.ok) {
  prindent();
  print_string(d.u.s);
  printf(",\n");
  free(d.u.s);
  continue;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_string_at`](../document.lm2#L23785):**

```lm2
document\config\tomlc99\toml_string_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2265)

Source: [toml.h:96](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L96) · [toml.h:97](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97) · [toml_cat.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L237)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_string_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97)


<a id="method-capi_0094f31730766ec6"></a>
## `toml_string_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_in ( const toml_table_t * arr , const char * key )
```

... retrieve values using key.

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  printf("},\n");
  stacktop--;
  continue;
}

d = toml_string_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = ", key);
  print_string(d.u.s);
  printf(",\n");
  free(d.u.s);
  continue;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_string_in`](../document.lm2#L23833):**

```lm2
document\config\tomlc99\toml_string_in(input_arr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2323)

Source: [toml.h:111](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L111) · [toml.h:112](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112) · [toml_cat.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L160)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_string_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112)


<a id="method-capi_84c3a3ce64cc9632"></a>
## `toml_table_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_table_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_table_t *`.

**Upstream usage excerpt:**

```c
static void print_table_array(toml_array_t *curarr) {
  int i;
  toml_table_t *tab;

  printf("[");
  for (i = 0; 0 != (tab = toml_table_at(curarr, i)); i++) {
    printf("%s", i > 0 ? "," : "");
    print_table(tab);
  }
  printf("]");
}

static void print_array(toml_array_t *curarr) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_table_at`](../document.lm2#L23755):**

```lm2
document\config\tomlc99\toml_table_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1960)

Source: [toml.h:104](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104) · [toml_json.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L145)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104)


<a id="method-capi_75f98c4e30a945af"></a>
## `toml_table_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_table_in ( const toml_table_t * tab , const char * key )
```

**Native result:** `toml_table_t *`.

**Upstream usage excerpt:**

```c

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
    } else if (0 != (arr = toml_array_in(curtab, key))) {
      print_array(arr);
    } else if (0 != (tab = toml_table_in(curtab, key))) {
      print_table(tab);
    } else {
      abort();
    }
  }
  printf("}");
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_table_in`](../document.lm2#L23874):**

```lm2
document\config\tomlc99\toml_table_in(input_tab input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1915)

Source: [toml.h:123](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123) · [toml_json.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123)


<a id="method-capi_1161bfb9f7724054"></a>
## `toml_table_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_table_key ( const toml_table_t * tab )
```

Return the key of a table

**Native result:** `const char *`.

**Call shape [`toml_table_key`](../document.lm2#L24025):**

```lm2
document\config\tomlc99\toml_table_key(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1952)

Source: [toml.h:150](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L150) · [toml.h:151](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)


<a id="method-capi_68b9cbed05e47c9a"></a>
## `toml_table_narr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_narr ( const toml_table_t * tab )
```

Return the number of arrays in a table

**Native result:** `int`.

**Call shape [`toml_table_narr`](../document.lm2#L24035):**

```lm2
document\config\tomlc99\toml_table_narr(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1948)

Source: [toml.h:144](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L144) · [toml.h:145](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_narr](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)


<a id="method-capi_378a55c6d3ed52a8"></a>
## `toml_table_nkval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_nkval ( const toml_table_t * tab )
```

Return the number of key-values in a table

**Native result:** `int`.

**Call shape [`toml_table_nkval`](../document.lm2#L24041):**

```lm2
document\config\tomlc99\toml_table_nkval(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1946)

Source: [toml.h:141](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L141) · [toml.h:142](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_nkval](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)


<a id="method-capi_0eade40fe32480b6"></a>
## `toml_table_ntab`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@const_toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_ntab ( const toml_table_t * tab )
```

Return the number of sub-tables in a table

**Native result:** `int`.

**Call shape [`toml_table_ntab`](../document.lm2#L24047):**

```lm2
document\config\tomlc99\toml_table_ntab(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1950)

Source: [toml.h:147](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L147) · [toml.h:148](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_ntab](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)


<a id="method-capi_c38484a05faf165c"></a>
## `toml_timestamp_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_timestamp_at ( const toml_array_t * arr , int idx )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%f,\n", d.u.d);
  continue;
}

d = toml_timestamp_at(curarr, i);
if (d.ok) {
  prindent();
  print_timestamp(d);
  printf(",\n");
  free(d.u.ts);
  continue;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_timestamp_at`](../document.lm2#L23791):**

```lm2
document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2293)

Source: [toml.h:101](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101) · [toml_cat.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L267)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_timestamp_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101)


<a id="method-capi_17a10be1d9259004"></a>
## `toml_timestamp_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@const_toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const_char_ptr` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_timestamp_in ( const toml_table_t * arr , const char * key )
```

**Native result:** `toml_datum_t`.

**Upstream usage excerpt:**

```c
  prindent();
  printf("%s = %f,\n", key, d.u.d);
  continue;
}

d = toml_timestamp_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = ", key);
  print_timestamp(d);
  printf(",\n");
  free(d.u.ts);
  continue;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

**Call shape [`toml_timestamp_in`](../document.lm2#L23839):**

```lm2
document\config\tomlc99\toml_timestamp_in(input_arr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2354)

Source: [toml.h:118](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118) · [toml_cat.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_timestamp_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118)


<a id="method-capi_47901208b90c119c"></a>
## `toml_ucs_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `int64_t` | Unicode code point to encode into UTF-8 bytes. † |
| `buf` | `char_array_6_parameter` | Destination for the UTF-8 byte sequence of one code point. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_ucs_to_utf8 ( int64_t code , char buf [ 6 ] )
```

Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

**Native result:** `int`.

**Call shape [`toml_ucs_to_utf8`](../document.lm2#L23700):**

```lm2
document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-198)

Source: [toml.c:193](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L193) · [toml.h:157](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_ucs_to_utf8](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)


<a id="method-capi_d2ce916e8e035c7e"></a>
## `toml_utf8_to_ucs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `orig` | `const_char_ptr` | Input UTF-8 sequence from which one code point is decoded. † |
| `len` | `int` | Number of available input bytes. † |
| `ret` | `@int64_t` | Receives the decoded Unicode code point. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_utf8_to_ucs ( const char * orig , int len , int64_t * ret )
```

Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

**Native result:** `int`.

**Call shape [`toml_utf8_to_ucs`](../document.lm2#L23686):**

```lm2
document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [toml.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-97)

Source: [toml.c:93](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L93) · [toml.h:156](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_utf8_to_ucs](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)
