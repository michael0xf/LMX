# Text search

Text search — the Apache APR-util and libdivsufsort libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\search`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9027) | Additional APR services: encoding, containers, XML and data access. |
| libdivsufsort | [Help](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9100) | Suffix-array construction and search expose exact index arrays for byte strings. |

## Contents

- [Search pattern preparation](#purpose-patterns)
- [Match searching](#purpose-search)
- [Results and resources](#purpose-resources)

<a id="purpose-patterns"></a>
## Search pattern preparation

Repeated searches can reuse a precompiled pattern. APR stores the prepared representation in a supplied pool and applies it to different input ranges.

| Arguments | Meaning and use |
| --- | --- |
| `p`, `s`, `case_sensitive` | An APR memory pool, string pattern and case-sensitivity flag. The prepared pattern lives in the supplied pool. |

- [`text\search\strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9077)

  Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm

  **Result:** a pointer to the compiled pattern, or NULL if compilation fails

  **Call shape [`apr_strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9077):**

  ```lm2
  text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
  ```

  <a id="worked-capi_3e7359a2f60634b1"></a>
  **LMX example · `apr_strmatch_precompile`**

  Save the address returned by `strmatch_precompile` and check it before accessing the data.

  ```lm2
  const: @text\search\apr_util\apr_strmatch_pattern: address := text\search\apr_util\strmatch_precompile(p s case_sensitive)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [apr_strmatch.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=en#line-82)

  Source: [apr_strmatch.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-67) · [LMX adapter: text.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9066) · [apr_strmatch.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-74) · [LMX adapter: text.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3e7359a2f60634b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-search"></a>
## Match searching

Suffix-array searching uses a prebuilt index of the source string. Results identify the matching range in that index; APR's simpler matching operates directly on a text range.

| Arguments | Meaning and use |
| --- | --- |
| `T`, `Tsize`, `SA`, `SAsize`, `left`, `P`, `Psize`, `c` | Source text/suffix array with sizes, pattern P/length or a single character c. Left receives the matching range’s start in the index. |

- [`text\search\strmatch`](../../docs/core_catalog/bindings/text.lm2#L9093)

  Search for a precompiled pattern within a string

  **Result:** A pointer to the first instance of the pattern in s, or
  NULL if not found

  **Call shape [`apr_strmatch`](../../docs/core_catalog/bindings/text.lm2#L9093):**

  ```lm2
  text\search\apr_util\strmatch(input_pattern input_s input_slen)
  ```

  <a id="worked-capi_43bcca599d1a80e1"></a>
  **LMX example · `apr_strmatch`**

  Save the address returned by `strmatch` and check it before accessing the data.

  ```lm2
  const: @char: address := text\search\apr_util\strmatch(pattern s slen)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  Source: [apr_strmatch.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-53) · [LMX adapter: text.lm2:9082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9082) · [apr_strmatch.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-61) · [LMX adapter: text.lm2:9082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_43bcca599d1a80e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\search\sa_search`](../../docs/core_catalog/bindings/text.lm2#L9376)

  Search for the pattern P in the string T.

  **Result:** The count of matches if no error occurred, -1 otherwise.

  **Call shape [`sa_search`](../../docs/core_catalog/bindings/text.lm2#L9376):**

  ```lm2
  text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **C implementation:** [utils.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

  Source: [utils.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-257) · [divsufsort.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-143) · [LMX adapter: text.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9356)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_c8c7c525f1a33517).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9328)

  Search for the pattern P in the string T.

  **Result:** The count of matches if no error occurred, -1 otherwise.

  **Call shape [`sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9328):**

  ```lm2
  text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **C implementation:** [utils.c:259 (sa_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

  Source: [divsufsort64.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-143) · [LMX adapter: text.lm2:9308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9308) · [divsufsort64.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-156) · [LMX adapter: text.lm2:9308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9308)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_83779f30125c1d5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9351)

  Search for the character c in the string T.

  **Result:** The count of matches if no error occurred, -1 otherwise.

  **Call shape [`sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9351):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **C implementation:** [utils.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

  Source: [utils.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-327) · [divsufsort.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-161) · [LMX adapter: text.lm2:9333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9333)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_c2391992e9bd7f39).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9303)

  Search for the character c in the string T.

  **Result:** The count of matches if no error occurred, -1 otherwise.

  **Call shape [`sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9303):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **C implementation:** [utils.c:329 (sa_simplesearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

  Source: [divsufsort64.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-161) · [LMX adapter: text.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9285) · [divsufsort64.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-173) · [LMX adapter: text.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9285)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_f6362690546d82d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

<a id="example-capi_c8c7c525f1a33517"></a>
### LMX example · `sa_search`

Find `ana` in `banana`. The suffix array `[5, 3, 1, 0, 4, 2]` orders the starting positions of suffixes alphabetically. Provide a slot for the first matching array index.

```lm2
CountOccurrences:
    const: @text\search\libdivsufsort\sauchar_t: original
    const: @text\search\libdivsufsort\sauchar_t: pattern
    const: @text\search\libdivsufsort\saidx_t: suffixes
    @text\search\libdivsufsort\saidx_t: firstMatch
    return: text\search\libdivsufsort\saidx_t
    run:
        text\search\libdivsufsort\saidx_t: textSize := 6
        text\search\libdivsufsort\saidx_t: patternSize := 3
        text\search\libdivsufsort\saidx_t: count := 6
        return: text\search\libdivsufsort\sa_search(original textSize pattern patternSize suffixes count firstMatch)
```

The count is 2. The matches start at offsets 1 and 3 in the original word and overlap by one letter.

[`sa_search`](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_c8c7c525f1a33517) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L92) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L119)

**Practical examples**

- [Find repeated text through a suffix array](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#scenario-more_data_divsufsort_search)

<a id="purpose-resources"></a>
## Results and resources

A suffix array orders suffix starting positions. The Burrows–Wheeler transform and its inverse use related indexes; 64 variants support 64-bit positions.

| Arguments | Meaning and use |
| --- | --- |
| `T`, `n`, `U`, `SA`, `A`, `idx`, `verbose` | Source T, output U and work index SA/A. N gives the length; idx stores the primary BWT position needed for inversion. |

- [`text\search\bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9261)

  Constructs the burrows-wheeler transformed string of a given string and suffix array.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9261):**

  ```lm2
  text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Burrows-Wheeler transform.

  </details>

  **C implementation:** [utils.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

  Source: [utils.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-51) · [divsufsort.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-101) · [LMX adapter: text.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9246)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_af48fd6d7626511a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9204)

  Constructs the burrows-wheeler transformed string of a given string and suffix array.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9204):**

  ```lm2
  text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
  ```

  **C implementation:** [utils.c:53 (bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

  Source: [divsufsort64.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-101) · [LMX adapter: text.lm2:9189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9189) · [divsufsort64.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-112) · [LMX adapter: text.lm2:9189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9189)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_2957d5a498a53626).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt`](../../docs/core_catalog/bindings/text.lm2#L9241)

  Constructs the burrows-wheeler transformed string of a given string.

  **Result:** The primary index if no error occurred, -1 or -2 otherwise.

  **Call shape [`divbwt`](../../docs/core_catalog/bindings/text.lm2#L9241):**

  ```lm2
  text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
  ```

  **C implementation:** [divsufsort.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

  Source: [divsufsort.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-80) · [LMX adapter: text.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9228) · [divsufsort.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-90) · [LMX adapter: text.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9228)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_1a7b6b762be13f3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9184)

  Constructs the burrows-wheeler transformed string of a given string.

  **Result:** The primary index if no error occurred, -1 or -2 otherwise.

  **Call shape [`divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9184):**

  ```lm2
  text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
  ```

  **C implementation:** [divsufsort.c:361 (divbwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

  Source: [divsufsort64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-80) · [LMX adapter: text.lm2:9171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9171) · [divsufsort64.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-90) · [LMX adapter: text.lm2:9171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9171)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_9648ae06163225a7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9166)

  Constructs the suffix array of a given string.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9166):**

  ```lm2
  text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - Function -

  </details>

  **C implementation:** [divsufsort.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

  Source: [divsufsort.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-329) · [divsufsort.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-69) · [LMX adapter: text.lm2:9155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9155)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_f6d85bd795f8a2c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

  <a id="scenario-more_data_divsufsort_search"></a>
  **Find repeated text through a suffix array**

  A suffix array sorts every ending of a string and stores each starting position. Build one for banana and find the interval whose suffixes begin with ana.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  DivsufsortSearch:
      return: int
      run:
          []char: sourceText := "banana\0"
          [6]int32_t:
              expected := [5, 3, 1, 0, 4, 2]
              suffixes
          int32_t: first := -1
          Standard\assert(text\search\divsufsort((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6) = 0)
          Standard\assert(text\search\sufcheck((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6, 0) = 0)
          Standard\assert(Standard\memcmp(@suffixes[0], @expected[0], 6 * sizeof(expected[0])) = 0)
          Standard\assert(text\search\sa_search((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), 6, (cast: (const: @text\search\libdivsufsort\sauchar_t) "ana"), 3, @suffixes[0], 6, @first) = 2)
          Standard\assert(first = 1 && suffixes[first] = 3 && suffixes[first + 1] = 1)
          Standard\puts("banana: ana occurs at positions 1 and 3")
          return: 0
  ```

  Check the complete order 5, 3, 1, 0, 4, 2 and two ana matches at source positions 1 and 3. Search returns an interval within the suffix array.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.lm3&lang=en&ref=main#line-1)

- [`text\search\divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9150)

  Constructs the suffix array of a given string.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9150):**

  ```lm2
  text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
  ```

  **C implementation:** [divsufsort.c:332 (divsufsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

  Source: [divsufsort64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-69) · [LMX adapter: text.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9139) · [divsufsort64.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-78) · [LMX adapter: text.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9139)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_f5d2f2b48925b702).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9387)

  Returns the version of the divsufsort library.

  **Result:** The version number string.

  **Call shape [`divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9387):**

  ```lm2
  text\search\libdivsufsort\divsufsort64_version()
  ```

  **C implementation:** [divsufsort.c:396 (divsufsort_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

  Source: [divsufsort64.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-92) · [LMX adapter: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380) · [divsufsort64.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-98) · [LMX adapter: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_0866815a9cada866).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9394)

  Returns the version of the divsufsort library.

  **Result:** The version number string.

  **Call shape [`divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9394):**

  ```lm2
  text\search\libdivsufsort\divsufsort_version()
  ```

  <a id="worked-capi_9125061f60b06864"></a>
  **LMX example · `divsufsort_version`**

  Save the address returned by `divsufsort_version` and check it before accessing the data.

  ```lm2
  const: @char: address := text\search\libdivsufsort\divsufsort_version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [divsufsort.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

  Source: [divsufsort.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-92) · [LMX adapter: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380) · [divsufsort.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-98) · [LMX adapter: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_9125061f60b06864).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9280)

  Inverse BW-transforms a given BWTed string.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9280):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Inverse Burrows-Wheeler transform.

  </details>

  **C implementation:** [utils.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

  Source: [utils.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-110) · [divsufsort.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-116) · [LMX adapter: text.lm2:9266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9266)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_4738d10ac93df67e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9223)

  Inverse BW-transforms a given BWTed string.

  **Result:** 0 if no error occurred, -1 or -2 otherwise.

  **Call shape [`inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9223):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
  ```

  **C implementation:** [utils.c:112 (inverse_bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

  Source: [divsufsort64.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-116) · [LMX adapter: text.lm2:9209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9209) · [divsufsort64.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-127) · [LMX adapter: text.lm2:9209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9209)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_4f695560a8afe151).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9134)

  Checks the correctness of a given suffix array.

  **Result:** 0 if no error occurred.

  **Call shape [`sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9134):**

  ```lm2
  text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checks the suffix array SA of the string T.

  </details>

  **C implementation:** [utils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

  Source: [utils.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-159) · [divsufsort.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-131) · [LMX adapter: text.lm2:9121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9121)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_7ac751ca212a143e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9116)

  Checks the correctness of a given suffix array.

  **Result:** 0 if no error occurred.

  **Call shape [`sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9116):**

  ```lm2
  text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
  ```

  **C implementation:** [utils.c:161 (sufcheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

  Source: [divsufsort64.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-131) · [LMX adapter: text.lm2:9103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9103) · [divsufsort64.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-141) · [LMX adapter: text.lm2:9103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9103)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#method-capi_4307fdc3ed19ce63).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

[All operator groups](../operators.en.md)
