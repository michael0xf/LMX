# CSS styles

CSS styles — the LibCSS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\css`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibCSS | [Help](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L24285) | Parse and select CSS using fixed-point numeric representations for supported CSS values. |

## Contents

- [Stylesheets](#purpose-stylesheet)
- [Style selection and cascade](#purpose-selection)
- [Properties and values](#purpose-properties)
- [Contexts and resources](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Stylesheets

Create a stylesheet, feed its text and signal the end of data. A selection context retains stylesheet order, which participates in the cascade.

| Arguments | Meaning and use |
| --- | --- |
| `sheet`, `ctx`, `parent`, `stylesheet`, `child` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `url`, `media`, `origin`, `index`, `disabled`, `data`, `len`, `params` | CSS bytes and length, base URL and sheet settings. Origin/media/index sets origin, conditions and cascade position; disabled excludes the sheet from selection. |

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25473)

  Append a stylesheet to a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25473):**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-309)

  Source: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dc9481c01608de7d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_append_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25525)

  Count the number of top-level sheets in a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25525):**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-428)

  Source: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e44b4587256a2cb8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_count_sheets](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25541)

  Retrieve a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25541):**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-446)

  Source: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_68e8cb54a596970c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_get_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25493)

  Insert a stylesheet into a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25493):**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-330)

  Source: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_af5f0b8f85d20410).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_insert_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25455)

  Remove a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25455):**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-394)

  Source: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_273e3251e86975fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_remove_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25606)

  Append source data to a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25606):**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-314)

  Source: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c524fac499dafeeb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_append_data](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25391)

  Create a stylesheet

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters,
  CSS_NOMEM on memory exhaustion

  **Call shape [`css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25391):**

  ```lm2
  document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-128)

  Source: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d68065ab8641ff8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26060)

  Flag that the last of a stylesheet's data has been seen

  **Result:** CSS_OK on success,
  CSS_IMPORTS_PENDING if there are imports pending,
  appropriate error otherwise

  **Call shape [`css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26060):**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-334)

  Source: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5b28013e80c753).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_data_done](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26067)

  Destroy a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26067):**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-255)

  Source: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea5c46202801267a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25661)

  Get disabled status of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25661):**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-557)

  Source: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5dd3193ae10b4656).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25634)

  Retrieve the language level of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25634):**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-470)

  Source: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9715894bede9ee21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_language_level](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25577)

  Retrieve the title associated with a stylesheet

  **Result:** CSS_Ok on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25577):**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-505)

  Source: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_48c7077751189a02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_title](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25590)

  Retrieve the URL associated with a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25590):**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-488)

  Source: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dcd5aaa34bbe30e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_url](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25695)

  Retrieve the next pending import for the parent stylesheet

  **Result:** CSS_OK on success,
  CSS_INVALID if there are no pending imports remaining

  The client must resolve the absolute URL of the imported stylesheet,
  using the parent's URL as the base. It must then fetch the imported
  stylesheet, and parse it to completion, including fetching any stylesheets
  it may import. The resultant sheet must then be registered with the
  parent using css_stylesheet_register_import().

  The client must then call this function again, to determine if there
  are any further imports for the parent stylesheet, and, if so,
  process them as described above.

  If the client is unable to fetch an imported stylesheet, it must
  register an empty stylesheet with the parent in its place.

  **Call shape [`css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25695):**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-400)

  Source: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bfa6e43f326a21d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_next_pending_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25648)

  Determine whether quirky parsing was permitted on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25648):**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-522)

  Source: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e9f2366b60474298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_quirks_allowed](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26049)

  Register an imported stylesheet with its parent

  **Result:** CSS_OK on success,
  CSS_INVALID if there are no outstanding imports,
  appropriate error otherwise.

  Ownership of the imported stylesheet is retained by the client.

  **Call shape [`css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26049):**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(input_parent input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-437)

  Source: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5c74fa3e4286fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_register_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25620)

  Set a stylesheet's disabled state

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25620):**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-574)

  Source: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9c46cefc8d04c715).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_set_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25709)

  Determine the memory-resident size of a stylesheet

  **Result:** CSS_OK on success.

  **Call shape [`css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25709):**

  ```lm2
  document\css\libcss\css_stylesheet_size(input_sheet input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-596)

  Source: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_722bc72dad943bde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25674)

  Determine whether quirky parsing was used on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25674):**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stylesheet.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-540)

  Source: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8643f22bc690e4db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_used_quirks](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

<a id="purpose-selection"></a>
## Style selection and cascade

After style selection, computed accessors read resolved properties: sizing, layout, colors and text. Inheritance and style composition are handled separately from CSS parsing.

### Layout and sizing

| Arguments | Meaning and use |
| --- | --- |
| `style`, `root` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx`, `available_px`, `px_out` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25719)

  **Call shape [`css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25719):**

  ```lm2
  document\css\libcss\css_computed_align_content(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1200)

  Source: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c9b9ba8bac8023fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25724)

  **Call shape [`css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25724):**

  ```lm2
  document\css\libcss\css_computed_align_items(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1205)

  Source: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a8fde3542ff7b2c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_items](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25729)

  **Call shape [`css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25729):**

  ```lm2
  document\css\libcss\css_computed_align_self(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1210)

  Source: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c6be7d348fd6cbec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_self](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25172)

  **Call shape [`css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25172):**

  ```lm2
  document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-965)

  Source: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0c042d9d479727f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24808)

  **Call shape [`css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24808):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-659)

  Source: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b268fa4c85a36298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25744)

  **Call shape [`css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25744):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1123)

  Source: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff7c95481ed2e994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24921)

  **Call shape [`css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24921):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-436)

  Source: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3d86e28379dbba51).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25749)

  **Call shape [`css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25749):**

  ```lm2
  document\css\libcss\css_computed_border_collapse(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-729)

  Source: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f1ab169b2c491612).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_collapse](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24814)

  **Call shape [`css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24814):**

  ```lm2
  document\css\libcss\css_computed_border_left_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-665)

  Source: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd9814eeea6c655a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25754)

  **Call shape [`css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25754):**

  ```lm2
  document\css\libcss\css_computed_border_left_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1128)

  Source: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7c4b48a30bf906b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L24928)

  **Call shape [`css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L24928):**

  ```lm2
  document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-442)

  Source: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7686248e1008f84b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24820)

  **Call shape [`css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24820):**

  ```lm2
  document\css\libcss\css_computed_border_right_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-653)

  Source: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3de720b500d46295).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25759)

  **Call shape [`css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25759):**

  ```lm2
  document\css\libcss\css_computed_border_right_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1118)

  Source: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e5a624529e0d35da).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L24935)

  **Call shape [`css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L24935):**

  ```lm2
  document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-430)

  Source: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_87179eb7351cd6b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25181)

  **Call shape [`css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25181):**

  ```lm2
  document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-364)

  Source: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8614575738748f5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24826)

  **Call shape [`css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24826):**

  ```lm2
  document\css\libcss\css_computed_border_top_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-647)

  Source: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_907c27bafcd5e22a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25764)

  **Call shape [`css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25764):**

  ```lm2
  document\css\libcss\css_computed_border_top_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1113)

  Source: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fb978c63ada390a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L24942)

  **Call shape [`css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L24942):**

  ```lm2
  document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-424)

  Source: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d9c0a2fd9a8f56e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L24949)

  **Call shape [`css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L24949):**

  ```lm2
  document\css\libcss\css_computed_bottom(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-560)

  Source: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4b8122c60dbd7531).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25769)

  **Call shape [`css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25769):**

  ```lm2
  document\css\libcss\css_computed_box_sizing(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-671)

  Source: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ba6ba5a12f344b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_box_sizing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25794)

  **Call shape [`css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25794):**

  ```lm2
  document\css\libcss\css_computed_clear(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-887)

  Source: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bcdcad5b71b006f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_clear](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25193)

  **Call shape [`css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25193):**

  ```lm2
  document\css\libcss\css_computed_column_count(input_style input_column_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-987)

  Source: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_555951df40efa7cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_count](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25799)

  **Call shape [`css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25799):**

  ```lm2
  document\css\libcss\css_computed_column_fill(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-993)

  Source: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7925b92ceb40ab97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_fill](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L24956)

  **Call shape [`css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L24956):**

  ```lm2
  document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-998)

  Source: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_39044cf8c064c97d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24838)

  **Call shape [`css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24838):**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1010)

  Source: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_37b6a1339cb0672d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25804)

  **Call shape [`css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25804):**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1022)

  Source: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cf069582bf9726bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L24963)

  **Call shape [`css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L24963):**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1027)

  Source: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51bbe120cad17832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25809)

  **Call shape [`css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25809):**

  ```lm2
  document\css\libcss\css_computed_column_span(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1041)

  Source: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_929e9fa2233bf63e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_span](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L24970)

  **Call shape [`css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L24970):**

  ```lm2
  document\css\libcss\css_computed_column_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1046)

  Source: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd4f832aa4197d4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24734)

  **Call shape [`css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24734):**

  ```lm2
  document\css\libcss\css_computed_display(input_style input_root)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1052)

  Source: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f2e12e301a92e3fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_display](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25819)

  **Call shape [`css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25819):**

  ```lm2
  document\css\libcss\css_computed_display_static(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1092)

  Source: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d28df76be62e36d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_display_static](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L24977)

  **Call shape [`css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L24977):**

  ```lm2
  document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1215)

  Source: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0a51c432d9732be4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_basis](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25829)

  **Call shape [`css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25829):**

  ```lm2
  document\css\libcss\css_computed_flex_direction(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1221)

  Source: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ec9c11a060b2f9f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24879)

  **Call shape [`css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24879):**

  ```lm2
  document\css\libcss\css_computed_flex_grow(input_style input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1226)

  Source: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6b451636e7a028d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_grow](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24885)

  **Call shape [`css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24885):**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(input_style input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1232)

  Source: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d88d157253acfde2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_shrink](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25834)

  **Call shape [`css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25834):**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1238)

  Source: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_180e044cf9db5661).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_wrap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25839)

  **Call shape [`css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25839):**

  ```lm2
  document\css\libcss\css_computed_float(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-826)

  Source: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2f2045241c1ad7c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_float](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L24991)

  **Call shape [`css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L24991):**

  ```lm2
  document\css\libcss\css_computed_height(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-676)

  Source: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d601333ca5cdb21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25859)

  **Call shape [`css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25859):**

  ```lm2
  document\css\libcss\css_computed_justify_content(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1243)

  Source: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b34dc0eb3875bba6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_justify_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L24998)

  **Call shape [`css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L24998):**

  ```lm2
  document\css\libcss\css_computed_left(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-598)

  Source: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0e15381201183947).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25014)

  **Call shape [`css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25014):**

  ```lm2
  document\css\libcss\css_computed_line_height(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-682)

  Source: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d4c1d50bbda43084).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_line_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25864)

  **Call shape [`css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25864):**

  ```lm2
  document\css\libcss\css_computed_list_style_position(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1163)

  Source: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3feeb693ea11d685).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25021)

  **Call shape [`css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25021):**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-712)

  Source: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d850f76876251c6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25028)

  **Call shape [`css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25028):**

  ```lm2
  document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-718)

  Source: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_11bf1fa480f71350).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25035)

  **Call shape [`css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25035):**

  ```lm2
  document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-706)

  Source: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_427ee470c36d7a2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25042)

  **Call shape [`css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25042):**

  ```lm2
  document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-700)

  Source: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d80a55932e4195f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25049)

  **Call shape [`css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25049):**

  ```lm2
  document\css\libcss\css_computed_max_height(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-744)

  Source: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_251e5b2d31c3aa2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_max_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25056)

  **Call shape [`css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25056):**

  ```lm2
  document\css\libcss\css_computed_max_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-750)

  Source: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_21467ef9da445572).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_max_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25063)

  **Call shape [`css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25063):**

  ```lm2
  document\css\libcss\css_computed_min_height(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-844)

  Source: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_86b67ba2c7176de2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_min_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25070)

  **Call shape [`css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25070):**

  ```lm2
  document\css\libcss\css_computed_min_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-863)

  Source: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56d680a3572bfb45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_min_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25204)

  **Call shape [`css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25204):**

  ```lm2
  document\css\libcss\css_computed_order(input_style input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1248)

  Source: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2149a281cbf7803f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_order](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25077)

  **Call shape [`css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25077):**

  ```lm2
  document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-351)

  Source: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51fa364151477df3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25879)

  **Call shape [`css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25879):**

  ```lm2
  document\css\libcss\css_computed_overflow_x(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-916)

  Source: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_14a1395eb7095fc1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_overflow_x](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25884)

  **Call shape [`css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25884):**

  ```lm2
  document\css\libcss\css_computed_overflow_y(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-921)

  Source: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d00ac3da1001fdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_overflow_y](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25084)

  **Call shape [`css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25084):**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-904)

  Source: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea28883186608fb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25091)

  **Call shape [`css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25091):**

  ```lm2
  document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-910)

  Source: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_157eff0bf3c8a666).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25098)

  **Call shape [`css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25098):**

  ```lm2
  document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-898)

  Source: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a47d359787ba5b78).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25105)

  **Call shape [`css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25105):**

  ```lm2
  document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-892)

  Source: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b0c98a5cfe15718).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L25904)

  **Call shape [`css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L25904):**

  ```lm2
  document\css\libcss\css_computed_position(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-926)

  Source: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3608aea2c7af298e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25112)

  **Call shape [`css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25112):**

  ```lm2
  document\css\libcss\css_computed_right(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-511)

  Source: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0d0092a1c6adbca3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L25914)

  **Call shape [`css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L25914):**

  ```lm2
  document\css\libcss\css_computed_text_align(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1168)

  Source: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_89fa87ae5ebce5b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25133)

  **Call shape [`css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25133):**

  ```lm2
  document\css\libcss\css_computed_top(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-472)

  Source: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_853c7b6b9ea19a1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25140)

  **Call shape [`css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25140):**

  ```lm2
  document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-412)

  Source: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cc009cefda557394).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_vertical_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25147)

  **Call shape [`css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25147):**

  ```lm2
  document\css\libcss\css_computed_width(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-807)

  Source: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_596a5dc5062839e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24790)

  Get the width property value in device pixels.

  **Result:** CSS_WIDTH_SET or CSS_WIDTH_AUTO.

  **Call shape [`css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24790):**

  ```lm2
  document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-756)

  Source: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0caeb8b00940f70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_width_px](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

### Backgrounds, borders and visibility

| Arguments | Meaning and use |
| --- | --- |
| `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `color`, `opacity`, `z_index` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25734)

  **Call shape [`css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25734):**

  ```lm2
  document\css\libcss\css_computed_background_attachment(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-724)

  Source: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff8701bf1d5f9499).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_attachment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24802)

  **Call shape [`css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24802):**

  ```lm2
  document\css\libcss\css_computed_background_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-688)

  Source: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5f8197c9547d4fe0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25279)

  **Call shape [`css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25279):**

  ```lm2
  document\css\libcss\css_computed_background_image(input_style input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-448)

  Source: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1d46a1f8f2615577).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25739)

  **Call shape [`css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25739):**

  ```lm2
  document\css\libcss\css_computed_background_repeat(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-882)

  Source: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6f14260b77dd80e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_repeat](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24832)

  **Call shape [`css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24832):**

  ```lm2
  document\css\libcss\css_computed_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-454)

  Source: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_077db7f2875e6d82).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24868)

  **Call shape [`css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24868):**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-937)

  Source: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_706627dc2811a6e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_fill_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24896)

  **Call shape [`css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24896):**

  ```lm2
  document\css\libcss\css_computed_opacity(input_style input_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-931)

  Source: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_73b45efb3af53c48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24844)

  **Call shape [`css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24844):**

  ```lm2
  document\css\libcss\css_computed_outline_color(input_style input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-345)

  Source: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_03bd466568cbad08).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25874)

  **Call shape [`css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25874):**

  ```lm2
  document\css\libcss\css_computed_outline_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1143)

  Source: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f4337afff33c482a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24907)

  **Call shape [`css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24907):**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-943)

  Source: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_132ec53bd8cd6762).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_stroke_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L25934)

  **Call shape [`css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L25934):**

  ```lm2
  document\css\libcss\css_computed_visibility(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1158)

  Source: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_98aec801991de0e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_visibility](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25237)

  **Call shape [`css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25237):**

  ```lm2
  document\css\libcss\css_computed_z_index(input_style input_z_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-694)

  Source: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baf343d3301bd45c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_z_index](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

### Fonts and text

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `names` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `result`, `results`, `media` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25297)

  **Call shape [`css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25297):**

  ```lm2
  document\css\libcss\css_computed_font_family(input_style input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1107)

  Source: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8fbe70a866e2a503).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_family](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L24984)

  **Call shape [`css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L24984):**

  ```lm2
  document\css\libcss\css_computed_font_size(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-418)

  Source: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0ecc82770deb999).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25844)

  **Call shape [`css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25844):**

  ```lm2
  document\css\libcss\css_computed_font_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-839)

  Source: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d5f03bac5f2ed943).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25849)

  **Call shape [`css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25849):**

  ```lm2
  document\css\libcss\css_computed_font_variant(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1097)

  Source: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ed42d0741c6d2334).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_variant](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25854)

  **Call shape [`css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25854):**

  ```lm2
  document\css\libcss\css_computed_font_weight(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1133)

  Source: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cfd99f8008d17782).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_weight](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25007)

  *************************************************************************** Property accessors * ****************************************************************************

  **Call shape [`css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25007):**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-339)

  Source: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_978188605ba42988).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_letter_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115)

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L25919)

  **Call shape [`css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L25919):**

  ```lm2
  document\css\libcss\css_computed_text_decoration(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1102)

  Source: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8b6397b6cfb44710).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_decoration](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25126)

  **Call shape [`css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25126):**

  ```lm2
  document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-954)

  Source: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_16ed1c995a3faf6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_indent](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L25924)

  **Call shape [`css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L25924):**

  ```lm2
  document\css\libcss\css_computed_text_transform(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-949)

  Source: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b10913bf6b5f5a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_transform](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L25939)

  **Call shape [`css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L25939):**

  ```lm2
  document\css\libcss\css_computed_white_space(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-960)

  Source: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bc15e74a25dbe04c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_white_space](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25154)

  **Call shape [`css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25154):**

  ```lm2
  document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-371)

  Source: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45aac5a3de0e3522).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_word_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L25944)

  **Call shape [`css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L25944):**

  ```lm2
  document\css\libcss\css_computed_writing_mode(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-377)

  Source: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2075d58ced58983f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_writing_mode](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25441)

  Search a selection context for defined font faces

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25441):**

  ```lm2
  document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1567)

  Source: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d55caf1b0213847).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_font_faces](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26022)

  Destroy a font-face result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26022):**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(input_results)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1676)

  Source: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a40eaf1db7860b35).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_font_faces_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

### Selection, composition and other properties

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `value`, `rect`, `content` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25774)

  **Call shape [`css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25774):**

  ```lm2
  document\css\libcss\css_computed_break_after(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-972)

  Source: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_939a37f458ac393b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25779)

  **Call shape [`css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25779):**

  ```lm2
  document\css\libcss\css_computed_break_before(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-977)

  Source: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e3a8cdddc8394cea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25784)

  **Call shape [`css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25784):**

  ```lm2
  document\css\libcss\css_computed_break_inside(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-982)

  Source: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b7198fe807ac25b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25789)

  **Call shape [`css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25789):**

  ```lm2
  document\css\libcss\css_computed_caption_side(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-734)

  Source: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2626f68cec4561a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_caption_side](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24856)

  **Call shape [`css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24856):**

  ```lm2
  document\css\libcss\css_computed_clip(input_style input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-400)

  Source: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45910c35c48ad55a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_clip](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25249)

  **Call shape [`css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25249):**

  ```lm2
  document\css\libcss\css_computed_content(input_style input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-406)

  Source: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a11fe91bde69df2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25261)

  **Call shape [`css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25261):**

  ```lm2
  document\css\libcss\css_computed_counter_increment(input_style input_counters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-382)

  Source: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3949bd2169abdc6a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_counter_increment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25267)

  **Call shape [`css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25267):**

  ```lm2
  document\css\libcss\css_computed_counter_reset(input_style input_counters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-388)

  Source: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e473c445e6b32615).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_counter_reset](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25319)

  **Call shape [`css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25319):**

  ```lm2
  document\css\libcss\css_computed_cursor(input_style input_urls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-394)

  Source: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1555b9cfa5e0d0bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_cursor](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25814)

  **Call shape [`css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25814):**

  ```lm2
  document\css\libcss\css_computed_direction(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-739)

  Source: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f0c2dc39f3745dc3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25824)

  **Call shape [`css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25824):**

  ```lm2
  document\css\libcss\css_computed_empty_cells(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-821)

  Source: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b4efa8165fab9328).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_empty_cells](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24722)

  Format a value into a text string controled by a list style

  **Result:** CSS_OK on success and the buffer and format_length updated

  **Call shape [`css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24722):**

  ```lm2
  document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [format_list_style.c:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1192)

  Source: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e25444f6455746ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_format_list_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25285)

  **Call shape [`css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25285):**

  ```lm2
  document\css\libcss\css_computed_list_style_image(input_style input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-460)

  Source: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7b19aecef074f4ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25869)

  **Call shape [`css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25869):**

  ```lm2
  document\css\libcss\css_computed_list_style_type(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1138)

  Source: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5acda1e1e09c6338).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_type](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25215)

  **Call shape [`css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25215):**

  ```lm2
  document\css\libcss\css_computed_orphans(input_style input_orphans)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1188)

  Source: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d524ffb05f9a8af6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_orphans](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L25889)

  **Call shape [`css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L25889):**

  ```lm2
  document\css\libcss\css_computed_page_break_after(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1173)

  Source: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e373f21ebf9cd16c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L25894)

  **Call shape [`css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L25894):**

  ```lm2
  document\css\libcss\css_computed_page_break_before(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1178)

  Source: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_daecb92acb9cc04b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25899)

  **Call shape [`css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25899):**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1183)

  Source: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85d1ac9ba3169d73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25308)

  **Call shape [`css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25308):**

  ```lm2
  document\css\libcss\css_computed_quotes(input_style input_quotes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-466)

  Source: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_168e069844c55cc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_quotes](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25119)

  **Call shape [`css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25119):**

  ```lm2
  document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1004)

  Source: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_77daa26727cc4206).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_row_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24701)

  Compose two computed styles

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24701):**

  ```lm2
  document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-296)

  Source: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ea89517dc21e917).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_style_compose](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L25998)

  Destroy a computed style

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L25998):**

  ```lm2
  document\css\libcss\css_computed_style_destroy(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-107)

  Source: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e1188fc0ff751cdc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_style_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L25909)

  **Call shape [`css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L25909):**

  ```lm2
  document\css\libcss\css_computed_table_layout(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1148)

  Source: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_441e9ecffe40cfe9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_table_layout](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L25929)

  **Call shape [`css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L25929):**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1153)

  Source: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cccaefa3af2bbf9c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_unicode_bidi](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25226)

  **Call shape [`css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25226):**

  ```lm2
  document\css\libcss\css_computed_widows(input_style input_widows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [computed.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1194)

  Source: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_637bcd8095608069).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_widows](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25563)

  Handle libcss_node_data on DOM changes/deletion.

  **Result:** CSS_OK on success, or appropriate error otherwise

  **Call shape [`css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25563):**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-184)

  Source: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1a90a59527bc0641).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_libcss_node_data_handler](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26079)

  Create a selection context

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26079):**

  ```lm2
  document\css\libcss\css_select_ctx_create(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-240)

  Source: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_515eca50da17d0ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26010)

  Destroy a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26010):**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-276)

  Source: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_162b0915aa5af4bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25511)

  Get a default style, e.g. for an implied element's anonymous box

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25511):**

  ```lm2
  document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-507)

  Source: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_df18c02f84a02de1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_default_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26034)

  Destroy a selection result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26034):**

  ```lm2
  document\css\libcss\css_select_results_destroy(input_results)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1540)

  Source: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d24c22db59b6570).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25421)

  Select a style for the given node

  **Result:** CSS_OK on success, appropriate error otherwise.

  In computing the style, no reference is made to the parent node's
  style. Therefore, the resultant computed style is not ready for
  immediate use, as some properties may be marked as inherited.
  Use css_computed_style_compose() to obtain a fully computed style.

  This two-step approach to style computation is designed to allow
  the client to store the partially computed style and efficiently
  update the fully computed style for a node when layout changes.

  **Call shape [`css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25421):**

  ```lm2
  document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [select.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1255)

  Source: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0675c075dbb701ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

<a id="purpose-properties"></a>
## Properties and values

A font face describes a font family and its available sources. Unit conversions relate CSS values to device dimensions using the required scale information.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `device_dpi`, `css_pixels`, `device_pixels` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | A font face and its sources: index selects a source, location returns its address and font_family returns the family name. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25347)

  Get the number of potential src locations for a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25347):**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-152)

  Source: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fd7a9b136d1567cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956)

  Get the style of font for a font-face.

  **Result:** The style, as a css_font_style_e

  **Call shape [`css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956):**

  ```lm2
  document\css\libcss\css_font_face_font_style(input_font_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-128)

  Source: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_724490157bf9407c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25963)

  Get the weight of font for a font-face.

  **Result:** The style, as a css_font_weight_e

  **Call shape [`css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25963):**

  ```lm2
  document\css\libcss\css_font_face_font_weight(input_font_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-139)

  Source: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_da5eb3a56742f09f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25333)

  Get a font-face's font-family name

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25333):**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-111)

  Source: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1371fe5a009f8cf8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25377)

  Get a specific src location from a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25377):**

  ```lm2
  document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-171)

  Source: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fc871ceb124df683).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L25975)

  Get the format of font for a font-face src.

  **Result:** The format, if specified

  **Call shape [`css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L25975):**

  ```lm2
  document\css\libcss\css_font_face_src_format(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-223)

  Source: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3972ad1227ba508b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25361)

  Get the location for a font-face src.

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25361):**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(input_src input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-194)

  Source: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a9810ee4e1dd79d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L25986)

  Get the location type for a font-face src.

  **Result:** The location type

  **Call shape [`css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L25986):**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [font_face.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-211)

  Source: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b31beab700c08902).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24347)

  Convert css pixels to physical pixels.

  **Result:** Length in device pixels.

  **Call shape [`css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24347):**

  ```lm2
  document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85)

  Source: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d0b443b616874540).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24360)

  Convert device pixels to css pixels.

  **Result:** Length in css pixels.

  **Call shape [`css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24360):**

  ```lm2
  document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99)

  Source: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c3a1d57d79f9b47b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24752)

  Convert a length to points (pt).

  **Result:** A length in points.

  **Call shape [`css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24752):**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unit.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-119)

  Source: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f95ceeafdd355ee3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24762)

  Convert a length to CSS pixels.

  **Result:** A length in CSS pixels.

  **Call shape [`css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24762):**

  ```lm2
  document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unit.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-338)

  Source: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e74ac8ef874528e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24772)

  Convert a length to device pixels.

  **Result:** A length in device pixels.

  **Call shape [`css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24772):**

  ```lm2
  document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unit.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-358)

  Source: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56f39ee9b76e6ffc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

<a id="purpose-resources"></a>
## Contexts and resources

libcss numbers use fixed-point representation. Integer or float conversion creates that representation; arithmetic operations preserve its scale.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Fixed-point arithmetic operands or a conversion value. Error is passed to the CSS error-text function. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24371)

  **Call shape [`css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24371):**

  ```lm2
  document\css\libcss\css_add_fixed(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29)

  Source: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_315cb96c839b6e83).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24377)

  **Call shape [`css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24377):**

  ```lm2
  document\css\libcss\css_divide_fixed(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55)

  Source: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baa366239306685c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24541)

  Convert a libcss error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape [`css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24541):**

  ```lm2
  document\css\libcss\css_error_to_string(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

  Source: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2565fef9f27072d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24469)

  **Call shape [`css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24469):**

  ```lm2
  document\css\libcss\css_float_to_fixed(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94)

  Source: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_eb8f485296e358af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24479)

  **Call shape [`css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24479):**

  ```lm2
  document\css\libcss\css_int_to_fixed(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81)

  Source: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d727ee68b3b0352c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24383)

  **Call shape [`css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24383):**

  ```lm2
  document\css\libcss\css_multiply_fixed(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68)

  Source: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e27868817aafe0c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24563)

  Round a css_fixed value to the nearest whole number.

  **Result:** The value rounded to a whole number.

  **Call shape [`css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24563):**

  ```lm2
  document\css\libcss\css_round_fixed(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165)

  Source: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a6202453d30e45bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24389)

  **Call shape [`css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24389):**

  ```lm2
  document\css\libcss\css_subtract_fixed(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42)

  Source: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85192469cad7a517).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

<a id="example-capi_d727ee68b3b0352c"></a>
### Call template: `document\css\css_int_to_fixed`

Integer 2 becomes fixed-point payload 2048 with ten fractional bits.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_int: a
        return: document\css\libcss\css_fixed
        run:
            return: document\css\css_int_to_fixed(a)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | `2` — Integer source value. |

The check expects the native result: `2048`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L60)

Test execution status: `NOT_RUN`.
