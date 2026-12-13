# documents:tomlc99 — method reference

Pinned source version: `62ce93ceb713`. License: MIT.

<a id="example"></a>
## LMX example · `toml_array_nelem`

Read the TOML entry `values = [1, 2, 3]`. Obtain the array with `toml_array_in` and keep the root table alive.

```lm2
ValuesCount:
    const: @document\config\tomlc99\toml_array_t: values
    return: int
    run:
        return: document\config\tomlc99\toml_array_nelem(values)
```

The length is 3, so indices 0, 1 and 2 are available. Release the table with `toml_free` after using the array.

[`toml_array_nelem`](#method-capi_f17a05b71ce615c8)

## Practical examples

- [Sum an array from TOML](#scenario-data_toml_array)
- [Extract an owned string from TOML](#scenario-data_toml_owned_string)
- [Read a nested TOML configuration table](#scenario-data_toml_server)

## Function examples

[`toml_array_key`](#worked-capi_9f74ed88731bde31)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9210f89c0c483df3"></a>
## `toml_array_at`

... retrieve array or table using index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_at ( const toml_array_t * arr , int idx )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_array_at`](../document.lm2#L24264):**

```lm2
document\config\tomlc99\toml_array_at(input_arr input_idx)
```

**C implementation:** [toml.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1956)

Source: [toml.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-102) · [LMX adapter: document.lm2:24256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256) · [toml.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:24256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256) · [toml_json.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-168)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:103 (tomlc99: toml_array_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:24256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256)


<a id="method-capi_77e21fd890345d6b"></a>
## `toml_array_in`

.. retrieve array or table using key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

**LMX result type:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_in ( const toml_table_t * tab , const char * key )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_array_in`](../document.lm2#L24383):**

```lm2
document\config\tomlc99\toml_array_in(input_tab input_key)
```

**C implementation:** [toml.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1906)

Source: [toml.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-120) · [LMX adapter: document.lm2:24375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375) · [toml.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:24375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375) · [toml_json.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-129)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:121 (tomlc99: toml_array_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:24375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375)


<a id="method-capi_9f74ed88731bde31"></a>
## `toml_array_key`

Return the key of an array

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `const: @char`.

```c
TOML_EXTERN const char * toml_array_key ( const toml_array_t * arr )
```

**Native result:** `const char *`.

**Call shape [`toml_array_key`](../document.lm2#L24524):**

```lm2
document\config\tomlc99\toml_array_key(input_arr)
```

<a id="worked-capi_9f74ed88731bde31"></a>
**LMX example · `toml_array_key`**

Save the address returned by `toml_array_key` and check it before accessing the data.

```lm2
const: @char: address := document\config\tomlc99\toml_array_key(arr)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [toml.c:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1942)

Source: [toml.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-138) · [LMX adapter: document.lm2:24518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518) · [toml.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:139 (tomlc99: toml_array_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518)


<a id="method-capi_6bac848a8e56de2f"></a>
## `toml_array_kind`

Return the array kind: 't'able, 'a'rray, 'v'alue, 'm'ixed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `char`.

```c
TOML_EXTERN char toml_array_kind ( const toml_array_t * arr )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_array_kind`](../document.lm2#L24507):**

```lm2
document\config\tomlc99\toml_array_kind(input_arr)
```

**C implementation:** [toml.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1928)

Source: [toml.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-129) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501) · [toml.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501) · [toml_json.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:130 (tomlc99: toml_array_kind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)


<a id="method-capi_f17a05b71ce615c8"></a>
## `toml_array_nelem`

... retrieve size of array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_array_nelem ( const toml_array_t * arr )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_array_nelem`](../document.lm2#L24534):**

```lm2
document\config\tomlc99\toml_array_nelem(input_arr)
```

**C implementation:** [toml.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1940)

Source: [toml.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-94) · [LMX adapter: document.lm2:24528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528) · [toml.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528) · [toml_json.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-164)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:95 (tomlc99: toml_array_nelem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528)


<a id="method-capi_637e536d5d965baf"></a>
## `toml_array_type`

For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |

**LMX result type:** `char`.

```c
TOML_EXTERN char toml_array_type ( const toml_array_t * arr )
```

**Native result:** `char`.

**Call shape [`toml_array_type`](../document.lm2#L24514):**

```lm2
document\config\tomlc99\toml_array_type(input_arr)
```

**C implementation:** [toml.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1930)

Source: [toml.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-132) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501) · [toml.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:136 (tomlc99: toml_array_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)


<a id="method-capi_b4e770b49faa2f07"></a>
## `toml_bool_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_bool_at`](../document.lm2#L24286):**

```lm2
document\config\tomlc99\toml_bool_at(input_arr input_idx)
```

**C implementation:** [toml.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2272)

Source: [toml.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:98 (tomlc99: toml_bool_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)


<a id="method-capi_ea0cd8ac819a0185"></a>
## `toml_bool_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_bool_in`](../document.lm2#L24334):**

```lm2
document\config\tomlc99\toml_bool_in(input_arr input_key)
```

**C implementation:** [toml.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2333)

Source: [toml.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-170)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:114 (tomlc99: toml_bool_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)


<a id="method-capi_f21c5d51df147b8d"></a>
## `toml_double_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_double_at`](../document.lm2#L24292):**

```lm2
document\config\tomlc99\toml_double_at(input_arr input_idx)
```

**C implementation:** [toml.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2286)

Source: [toml.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-260)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:100 (tomlc99: toml_double_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)


<a id="method-capi_730875c89f027077"></a>
## `toml_double_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_double_in`](../document.lm2#L24340):**

```lm2
document\config\tomlc99\toml_double_in(input_arr input_key)
```

**C implementation:** [toml.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2347)

Source: [toml.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-184)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:116 (tomlc99: toml_double_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)


<a id="method-capi_7a6fd6cc0cb8d1f7"></a>
## `toml_free`

Free the table returned by toml_parse() or toml_parse_file(). Once this function is called, any handles accessed through this tab directly or indirectly are no longer valid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

```c
TOML_EXTERN void toml_free ( toml_table_t * tab )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_free`](../document.lm2#L24578):**

```lm2
document\config\tomlc99\toml_free(input_tab)
```

**C implementation:** [toml.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1583)

Source: [toml.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-58) · [LMX adapter: document.lm2:24572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572) · [toml.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572) · [toml_json.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-204)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:62 (tomlc99: toml_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572)


<a id="method-capi_4374b2a1f03ccada"></a>
## `toml_int_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_int_at`](../document.lm2#L24298):**

```lm2
document\config\tomlc99\toml_int_at(input_arr input_idx)
```

**C implementation:** [toml.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2279)

Source: [toml.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-253)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:99 (tomlc99: toml_int_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)


<a id="method-capi_bb64740d2b42fc09"></a>
## `toml_int_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_int_in`](../document.lm2#L24346):**

```lm2
document\config\tomlc99\toml_int_in(input_arr input_key)
```

**C implementation:** [toml.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2340)

Source: [toml.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:115 (tomlc99: toml_int_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)


<a id="method-capi_59e49fa8ca06d773"></a>
## `toml_key_exists`

... returns 1 if key exists in tab, 0 otherwise

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_key_exists ( const toml_table_t * tab , const char * key )
```

**Native result:** `int`.

**Call shape [`toml_key_exists`](../document.lm2#L24371):**

```lm2
document\config\tomlc99\toml_key_exists(input_tab input_key)
```

**C implementation:** [toml.c:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1880)

Source: [toml.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-109) · [LMX adapter: document.lm2:24363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363) · [toml.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:24363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:110 (tomlc99: toml_key_exists)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:24363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363)


<a id="method-capi_013ef6d12a9986db"></a>
## `toml_key_in`

... retrieve the key in table at keyidx. Return 0 if out of range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `keyidx` | `int` | Zero-based position of the table key to enumerate. † |

**LMX result type:** `const: @char`.

```c
TOML_EXTERN const char * toml_key_in ( const toml_table_t * tab , int keyidx )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_key_in`](../document.lm2#L24418):**

```lm2
document\config\tomlc99\toml_key_in(input_tab input_keyidx)
```

**C implementation:** [toml.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1865)

Source: [toml.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-107) · [LMX adapter: document.lm2:24410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410) · [toml.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410) · [toml_json.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-121)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:108 (tomlc99: toml_key_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410)


<a id="method-capi_e9da4580c34079bf"></a>
## `toml_parse`

Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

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

**Native result:** `toml_table_t *`.

**Call shape [`toml_parse`](../document.lm2#L24251):**

```lm2
document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
```

**C implementation:** [toml.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1402)

Source: [toml.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-51) · [LMX adapter: document.lm2:24241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241) · [toml.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:24241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241) · [toml.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:24241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:55 (tomlc99: toml_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:24241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241)


<a id="method-capi_a7e2c8a4373ace87"></a>
## `toml_parse_file`

Parse a file. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_parse_file`](../document.lm2#L24236):**

```lm2
document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
```

**C implementation:** [toml.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1480)

Source: [toml.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-46) · [LMX adapter: document.lm2:24226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226) · [toml.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:24226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226) · [toml_json.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:49 (tomlc99: toml_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:24226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226)


<a id="method-capi_ac66702396f1ee0a"></a>
## `toml_raw_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_raw_at`](../document.lm2#L24322):**

```lm2
document\config\tomlc99\toml_raw_at(input_arr input_idx)
```

**C implementation:** [toml.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1924)

Source: [toml.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:24315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24315) · [toml_json.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-178)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:167 (tomlc99: toml_raw_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:24315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24315)

<a id="scenario-data_toml_array"></a>
**Sum an array from TOML**

Retrieve the weights array and read each value as a 64-bit integer. Use the array size as the loop bound and check every conversion.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlArray:
    return: int
    run:
        []char:
            weightsKey := "weights\0"
            sourceBytes := "weights = [3, 5, 8]\n\0"
        const: @char: source := @sourceBytes[0]
        @char:
            configuration := Standard\malloc(Standard\strlen(source) + 1)
            error := Standard\malloc(200)
        Standard\assert(configuration != 0 && error != 0)
        Standard\strcpy(configuration, source)
        @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
        Standard\assert(root != 0)
        @document\config\tomlc99\toml_array_t: weights := document\config\toml_array_in(root, @weightsKey[0])
        Standard\assert(weights != 0)
        int: count := document\config\toml_array_nelem(weights)
        int64_t:
            total := 0
            value := 0
        int: i := 0
        while: i < count
            Standard\assert(document\config\toml_rtoi(document\config\toml_raw_at(weights, i), @value) = 0)
            total := total + value
            i := i + 1
        Standard\assert(count = 3 && total = 16)
        Standard\assert(count = 3 && total = 16)
        Standard\puts("weights: 3, total: 16")
        document\config\toml_free(root)
        Standard\free(error)
        Standard\free(configuration)
        return: 0
```

The three weights 3, 5 and 8 sum to 16. The array belongs to the TOML tree and is released with its root.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.lm3&lang=en&ref=main#line-1)


<a id="method-capi_84c69666f59c6af0"></a>
## `toml_raw_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_raw_in`](../document.lm2#L24405):**

```lm2
document\config\tomlc99\toml_raw_in(input_tab input_key)
```

**C implementation:** [toml.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1897)

Source: [toml.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24398) · [toml_json.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:166 (tomlc99: toml_raw_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24398)


<a id="method-capi_e50847cc2583c521"></a>
## `toml_rtob`

Raw to boolean

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@int` | Receives the parsed Boolean as zero or nonzero. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtob ( toml_raw_t s , int * ret )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_rtob`](../document.lm2#L24459):**

```lm2
document\config\tomlc99\toml_rtob(input_s input_ret)
```

**C implementation:** [toml.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2055)

Source: [toml.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2054) · [toml.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24451) · [toml_json.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-83)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:169 (tomlc99: toml_rtob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24451)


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

**Call shape [`toml_rtod`](../document.lm2#L24430):**

```lm2
document\config\tomlc99\toml_rtod(input_s input_ret)
```

**C implementation:** [toml.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2205)

Source: [toml.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24423)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:171 (tomlc99: toml_rtod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24423)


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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_rtod_ex`](../document.lm2#L24446):**

```lm2
document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
```

**C implementation:** [toml.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2146)

Source: [toml.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435) · [toml_json.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-85)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:172 (tomlc99: toml_rtod_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)


<a id="method-capi_aa4ef7b1d4a1edb2"></a>
## `toml_rtoi`

Raw to integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `toml_raw_t` | Raw TOML value text to convert to the requested native value. † |
| `ret` | `@int64_t` | Receives the parsed signed 64-bit integer. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_rtoi ( toml_raw_t s , int64_t * ret )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_rtoi`](../document.lm2#L24472):**

```lm2
document\config\tomlc99\toml_rtoi(input_s input_ret)
```

**C implementation:** [toml.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2073)

Source: [toml.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2072) · [toml.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24464) · [toml_json.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-81)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:170 (tomlc99: toml_rtoi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24464)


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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_rtos`](../document.lm2#L24484):**

```lm2
document\config\tomlc99\toml_rtos(input_s input_ret)
```

**C implementation:** [toml.c:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2210)

Source: [toml.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24477) · [toml_json.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:168 (tomlc99: toml_rtos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24477)

<a id="scenario-data_toml_owned_string"></a>
**Extract an owned string from TOML**

Convert a TOML string containing the escape \n into a string with an actual newline. toml_rtos allocates an independent buffer that can outlive the configuration tree.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlOwnedString:
    return: int
    run:
        []char:
            titleKey := "title\0"
            sourceBytes := "title = \"Line\\nTwo\"\n\0"
        const: @char: source := @sourceBytes[0]
        @char:
            configuration := Standard\malloc(Standard\strlen(source) + 1)
            error := Standard\malloc(200)
            title := 0
        Standard\assert(configuration != 0 && error != 0)
        Standard\strcpy(configuration, source)
        @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
        Standard\assert(root != 0)
        Standard\assert(document\config\toml_rtos(document\config\toml_raw_in(root, @titleKey[0]), @title) = 0)
        Standard\assert(title != 0)
        document\config\toml_free(root)
        Standard\free(error)
        Standard\free(configuration)
        Standard\assert(Standard\strcmp(title, "Line\nTwo") = 0)
        Standard\assert(Standard\strlen(title) = 8)
        Standard\puts("title bytes: 8")
        Standard\free(title)
        return: 0
```

After freeing the tree, the value still contains Line, a newline and Two: eight bytes in total. Free its own buffer last.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.lm3&lang=en&ref=main#line-1)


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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_rtots`](../document.lm2#L24496):**

```lm2
document\config\tomlc99\toml_rtots(input_s input_ret)
```

**C implementation:** [toml.c:1966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1966)

Source: [toml.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24489) · [toml_json.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-87)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:173 (tomlc99: toml_rtots)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24489)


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

**Call shape [`toml_set_memutil`](../document.lm2#L24192):**

```lm2
document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
```

**C implementation:** [toml.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-41)

Source: [toml.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:24186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:158 (tomlc99: toml_set_memutil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:24186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)


<a id="method-capi_01b0211771c2d7b3"></a>
## `toml_string_at`

... retrieve values using index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `idx` | `int` | Zero-based index of the requested array element. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_at ( const toml_array_t * arr , int idx )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_string_at`](../document.lm2#L24305):**

```lm2
document\config\tomlc99\toml_string_at(input_arr input_idx)
```

**C implementation:** [toml.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2265)

Source: [toml.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-96) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-237)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:97 (tomlc99: toml_string_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)


<a id="method-capi_0094f31730766ec6"></a>
## `toml_string_in`

... retrieve values using key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

**LMX result type:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_in ( const toml_table_t * arr , const char * key )
```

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_string_in`](../document.lm2#L24353):**

```lm2
document\config\tomlc99\toml_string_in(input_arr input_key)
```

**C implementation:** [toml.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2323)

Source: [toml.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-111) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-160)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:112 (tomlc99: toml_string_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)


<a id="method-capi_84c3a3ce64cc9632"></a>
## `toml_table_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_table_at`](../document.lm2#L24275):**

```lm2
document\config\tomlc99\toml_table_at(input_arr input_idx)
```

**C implementation:** [toml.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1960)

Source: [toml.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:24268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24268) · [toml_json.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-145)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:104 (tomlc99: toml_table_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:24268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24268)


<a id="method-capi_75f98c4e30a945af"></a>
## `toml_table_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_table_in`](../document.lm2#L24394):**

```lm2
document\config\tomlc99\toml_table_in(input_tab input_key)
```

**C implementation:** [toml.c:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1915)

Source: [toml.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24387) · [toml_json.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:123 (tomlc99: toml_table_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24387)

<a id="scenario-data_toml_server"></a>
**Read a nested TOML configuration table**

Parse the server section and convert its fields to an integer and a boolean. Checking each conversion distinguishes a valid value from a missing field or an incompatible type.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlServer:
    return: int
    run:
        []char:
            sectionName := "server\0"
            portKey := "port\0"
            enabledKey := "enabled\0"
            sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
        const: @char: source := @sourceBytes[0]
        @char:
            configuration := Standard\malloc(Standard\strlen(source) + 1)
            error := Standard\malloc(200)
        Standard\assert(configuration != 0 && error != 0)
        Standard\strcpy(configuration, source)
        @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
        Standard\assert(root != 0)
        @document\config\tomlc99\toml_table_t: server := document\config\toml_table_in(root, @sectionName[0])
        Standard\assert(server != 0)
        int64_t: port := 0
        int: enabled := 0
        Standard\assert(document\config\toml_rtoi(document\config\toml_raw_in(server, @portKey[0]), @port) = 0)
        Standard\assert(document\config\toml_rtob(document\config\toml_raw_in(server, @enabledKey[0]), @enabled) = 0)
        Standard\assert(port = 8080 && enabled = 1)
        Standard\assert(port = 8080 && enabled = 1)
        Standard\puts("server port: 8080, enabled: 1")
        document\config\toml_free(root)
        Standard\free(error)
        Standard\free(configuration)
        return: 0
```

The port is 8080 and enabled is true. Release the configuration tree and its working buffers after reading the settings.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1161bfb9f7724054"></a>
## `toml_table_key`

Return the key of a table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `const: @char`.

```c
TOML_EXTERN const char * toml_table_key ( const toml_table_t * tab )
```

**Native result:** `const char *`.

**Call shape [`toml_table_key`](../document.lm2#L24545):**

```lm2
document\config\tomlc99\toml_table_key(input_tab)
```

**C implementation:** [toml.c:1952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1952)

Source: [toml.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-150) · [LMX adapter: document.lm2:24539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539) · [toml.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:151 (tomlc99: toml_table_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539)


<a id="method-capi_68b9cbed05e47c9a"></a>
## `toml_table_narr`

Return the number of arrays in a table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_narr ( const toml_table_t * tab )
```

**Native result:** `int`.

**Call shape [`toml_table_narr`](../document.lm2#L24555):**

```lm2
document\config\tomlc99\toml_table_narr(input_tab)
```

**C implementation:** [toml.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1948)

Source: [toml.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-144) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:145 (tomlc99: toml_table_narr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)


<a id="method-capi_378a55c6d3ed52a8"></a>
## `toml_table_nkval`

Return the number of key-values in a table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_nkval ( const toml_table_t * tab )
```

**Native result:** `int`.

**Call shape [`toml_table_nkval`](../document.lm2#L24561):**

```lm2
document\config\tomlc99\toml_table_nkval(input_tab)
```

**C implementation:** [toml.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1946)

Source: [toml.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-141) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:142 (tomlc99: toml_table_nkval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)


<a id="method-capi_0eade40fe32480b6"></a>
## `toml_table_ntab`

Return the number of sub-tables in a table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @toml_table_t` | Parsed TOML table containing key/value entries, arrays and nested tables. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_table_ntab ( const toml_table_t * tab )
```

**Native result:** `int`.

**Call shape [`toml_table_ntab`](../document.lm2#L24567):**

```lm2
document\config\tomlc99\toml_table_ntab(input_tab)
```

**C implementation:** [toml.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1950)

Source: [toml.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-147) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:148 (tomlc99: toml_table_ntab)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)


<a id="method-capi_c38484a05faf165c"></a>
## `toml_timestamp_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_array_t` | Parsed TOML array retaining its elements and element-kind information. † |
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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_timestamp_at`](../document.lm2#L24311):**

```lm2
document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
```

**C implementation:** [toml.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2293)

Source: [toml.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-267)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:101 (tomlc99: toml_timestamp_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:24279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)


<a id="method-capi_17a10be1d9259004"></a>
## `toml_timestamp_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @toml_table_t` | Parsed TOML array retaining its elements and element-kind information. † |
| `key` | `const: @char` | Table-member key identifying the value to look up. † |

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

Supply TOML on standard input or name an input file. Example license — MIT.

**Call shape [`toml_timestamp_in`](../document.lm2#L24359):**

```lm2
document\config\tomlc99\toml_timestamp_in(input_arr input_key)
```

**C implementation:** [toml.c:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2354)

Source: [toml.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:118 (tomlc99: toml_timestamp_in)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)


<a id="method-capi_47901208b90c119c"></a>
## `toml_ucs_to_utf8`

Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `int64_t` | Unicode code point to encode into UTF-8 bytes. † |
| `buf` | `@[]char` | Destination for the UTF-8 byte sequence of one code point. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_ucs_to_utf8 ( int64_t code , char buf [ 6 ] )
```

**Native result:** `int`.

**Call shape [`toml_ucs_to_utf8`](../document.lm2#L24221):**

```lm2
document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
```

**C implementation:** [toml.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-198)

Source: [toml.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-193) · [toml.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:24212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24212)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:157 (tomlc99: toml_ucs_to_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:24212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24212)


<a id="method-capi_d2ce916e8e035c7e"></a>
## `toml_utf8_to_ucs`

Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `orig` | `const: @char` | Input UTF-8 sequence from which one code point is decoded. † |
| `len` | `int` | Number of available input bytes. † |
| `ret` | `@int64_t` | Receives the decoded Unicode code point. † |

**LMX result type:** `int`.

```c
TOML_EXTERN int toml_utf8_to_ucs ( const char * orig , int len , int64_t * ret )
```

**Native result:** `int`.

**Call shape [`toml_utf8_to_ucs`](../document.lm2#L24207):**

```lm2
document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
```

**C implementation:** [toml.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-97)

Source: [toml.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-93) · [toml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:24197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:156 (tomlc99: toml_utf8_to_ucs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:24197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24197)
