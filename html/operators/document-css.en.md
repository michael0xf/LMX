# CSS styles

CSS styles — the LibCSS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\css`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibCSS | [Help](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L24419) | Parse and select CSS using fixed-point numeric representations for supported CSS values. |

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

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25585)

  Append a stylesheet to a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25585):**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
  ```

  **C implementation:** [select.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-309)

  Source: [select.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-300) · [select.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-205) · [LMX adapter: document.lm2:25572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25572)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dc9481c01608de7d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:205 (libcss: css_select_ctx_append_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-205) · [LMX adapter: document.lm2:25572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25572)

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25637)

  Count the number of top-level sheets in a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25637):**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
  ```

  **C implementation:** [select.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-428)

  Source: [select.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-421) · [select.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-214) · [LMX adapter: document.lm2:25628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25628)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e44b4587256a2cb8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:214 (libcss: css_select_ctx_count_sheets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-214) · [LMX adapter: document.lm2:25628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25628)

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25653)

  Retrieve a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25653):**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
  ```

  **C implementation:** [select.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-446)

  Source: [select.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-438) · [select.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-215) · [LMX adapter: document.lm2:25642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25642)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_68e8cb54a596970c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:215 (libcss: css_select_ctx_get_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-215) · [LMX adapter: document.lm2:25642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25642)

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25605)

  Insert a stylesheet into a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25605):**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
  ```

  **C implementation:** [select.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-330)

  Source: [select.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-320) · [select.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-208) · [LMX adapter: document.lm2:25590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25590)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_af5f0b8f85d20410).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:208 (libcss: css_select_ctx_insert_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-208) · [LMX adapter: document.lm2:25590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25590)

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25567)

  Remove a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25567):**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
  ```

  **C implementation:** [select.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-394)

  Source: [select.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-387) · [select.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-211) · [LMX adapter: document.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25558)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_273e3251e86975fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:211 (libcss: css_select_ctx_remove_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-211) · [LMX adapter: document.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25558)

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25718)

  Append source data to a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25718):**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
  ```

  **C implementation:** [stylesheet.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-314)

  Source: [stylesheet.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-306) · [stylesheet.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-142) · [LMX adapter: document.lm2:25707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25707)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c524fac499dafeeb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:142 (libcss: css_stylesheet_append_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-142) · [LMX adapter: document.lm2:25707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25707)

  <a id="scenario-more_data_css_stylesheet"></a>
  **Load a stylesheet and add it to the cascade**

  Parse a CSS rule for a heading’s color and font size. A selection context stores stylesheets participating in the cascade, the order used to apply rules to elements.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libcss.lm2"

  CssStylesheet:
      return: int
      run:
          []char: text := "h1 { color: red; font-size: 20px; }\0"
          CssNative\Parameters: options
          Standard\memset(@options, 0, sizeof(options))
          @document\css\libcss\css_stylesheet: sheet
          @document\css\libcss\css_select_ctx: context
          size_t: before
          size_t: after
          uint32_t: count
          options\params_version := CssNative\CSS_STYLESHEET_PARAMS_VERSION_1()
          options\level := CssNative\CSS_LEVEL_21()
          options\charset := "UTF-8"
          options\url := "fixture.css"
          options\resolve := CssNative\resolveUrlCallback()
          Standard\assert(document\css\css_stylesheet_create(@options, @sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_size(sheet, @before) = CssNative\CSS_OK())
          document\css\libcss\css_error: status := document\css\css_stylesheet_append_data(sheet, (cast: (const: @uint8_t) @text[0]), Standard\strlen(@text[0]))
          Standard\assert(status = CssNative\CSS_OK() || status = CssNative\CSS_NEEDDATA())
          Standard\assert(document\css\css_stylesheet_data_done(sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_size(sheet, @after) = CssNative\CSS_OK() && after > before)
          Standard\assert(document\css\css_select_ctx_create(@context) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_append_sheet(context, sheet, CssNative\CSS_ORIGIN_AUTHOR(), 0) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 1)
          Standard\assert(document\css\css_select_ctx_remove_sheet(context, sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 0)
          Standard\assert(document\css\css_select_ctx_destroy(context) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_destroy(sheet) = CssNative\CSS_OK())
          Standard\puts("CSS rule parsed; cascade sheet count: 1 -> 0")
          return: 0
  ```

  Parsing increases the stylesheet’s stored size; adding and removing it changes the context’s sheet count from zero to one and back. Release the context before the stylesheet.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.lm3&lang=en&ref=main#line-1)

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25503)

  Create a stylesheet

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters,
  CSS_NOMEM on memory exhaustion

  **Call shape [`css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25503):**

  ```lm2
  document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
  ```

  **C implementation:** [stylesheet.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-128)

  Source: [stylesheet.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-119) · [stylesheet.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-138) · [LMX adapter: document.lm2:25494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25494)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d68065ab8641ff8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:138 (libcss: css_stylesheet_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-138) · [LMX adapter: document.lm2:25494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25494)

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26174)

  Flag that the last of a stylesheet's data has been seen

  **Result:** CSS_OK on success,
  CSS_IMPORTS_PENDING if there are imports pending,
  appropriate error otherwise

  **Call shape [`css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26174):**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(input_sheet)
  ```

  **C implementation:** [stylesheet.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-334)

  Source: [stylesheet.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-326) · [stylesheet.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-144) · [LMX adapter: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5b28013e80c753).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:144 (libcss: css_stylesheet_data_done)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-144) · [LMX adapter: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26181)

  Destroy a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26181):**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(input_sheet)
  ```

  **C implementation:** [stylesheet.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-255)

  Source: [stylesheet.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-249) · [stylesheet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-140) · [LMX adapter: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea5c46202801267a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:140 (libcss: css_stylesheet_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-140) · [LMX adapter: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25773)

  Get disabled status of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25773):**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
  ```

  **C implementation:** [stylesheet.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-557)

  Source: [stylesheet.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-550) · [stylesheet.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-158) · [LMX adapter: document.lm2:25764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25764)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5dd3193ae10b4656).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:158 (libcss: css_stylesheet_get_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-158) · [LMX adapter: document.lm2:25764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25764)

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25746)

  Retrieve the language level of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25746):**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
  ```

  **C implementation:** [stylesheet.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-470)

  Source: [stylesheet.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-463) · [stylesheet.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-151) · [LMX adapter: document.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25737)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9715894bede9ee21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:151 (libcss: css_stylesheet_get_language_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-151) · [LMX adapter: document.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25737)

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25689)

  Retrieve the title associated with a stylesheet

  **Result:** CSS_Ok on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25689):**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
  ```

  **C implementation:** [stylesheet.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-505)

  Source: [stylesheet.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-498) · [stylesheet.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-154) · [LMX adapter: document.lm2:25680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25680)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_48c7077751189a02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:154 (libcss: css_stylesheet_get_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-154) · [LMX adapter: document.lm2:25680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25680)

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25702)

  Retrieve the URL associated with a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25702):**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
  ```

  **C implementation:** [stylesheet.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-488)

  Source: [stylesheet.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-481) · [stylesheet.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-153) · [LMX adapter: document.lm2:25693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25693)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dcd5aaa34bbe30e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:153 (libcss: css_stylesheet_get_url)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-153) · [LMX adapter: document.lm2:25693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25693)

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25807)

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

  **Call shape [`css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25807):**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
  ```

  **C implementation:** [stylesheet.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-400)

  Source: [stylesheet.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-378) · [stylesheet.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-146) · [LMX adapter: document.lm2:25791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25791)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bfa6e43f326a21d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:146 (libcss: css_stylesheet_next_pending_import)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-146) · [LMX adapter: document.lm2:25791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25791)

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25760)

  Determine whether quirky parsing was permitted on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25760):**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
  ```

  **C implementation:** [stylesheet.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-522)

  Source: [stylesheet.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-515) · [stylesheet.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-155) · [LMX adapter: document.lm2:25751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25751)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e9f2366b60474298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:155 (libcss: css_stylesheet_quirks_allowed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-155) · [LMX adapter: document.lm2:25751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25751)

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26163)

  Register an imported stylesheet with its parent

  **Result:** CSS_OK on success,
  CSS_INVALID if there are no outstanding imports,
  appropriate error otherwise.

  Ownership of the imported stylesheet is retained by the client.

  **Call shape [`css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26163):**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(input_parent input_child)
  ```

  **C implementation:** [stylesheet.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-437)

  Source: [stylesheet.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-426) · [stylesheet.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-148) · [LMX adapter: document.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26153)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5c74fa3e4286fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:148 (libcss: css_stylesheet_register_import)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-148) · [LMX adapter: document.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26153)

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25732)

  Set a stylesheet's disabled state

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25732):**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
  ```

  **C implementation:** [stylesheet.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-574)

  Source: [stylesheet.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-567) · [stylesheet.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-159) · [LMX adapter: document.lm2:25723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25723)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9c46cefc8d04c715).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:159 (libcss: css_stylesheet_set_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-159) · [LMX adapter: document.lm2:25723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25723)

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25821)

  Determine the memory-resident size of a stylesheet

  **Result:** CSS_OK on success.

  **Call shape [`css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25821):**

  ```lm2
  document\css\libcss\css_stylesheet_size(input_sheet input_size)
  ```

  <a id="worked-capi_722bc72dad943bde"></a>
  **LMX example · `css_stylesheet_size`**

  Call `css_stylesheet_size` once and compare the status with the one expected for this case.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_stylesheet_size(sheet size)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  note: The returned size will not include the size of interned strings
  or imported stylesheets.

  </details>

  **C implementation:** [stylesheet.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-596)

  Source: [stylesheet.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-586) · [stylesheet.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-161) · [LMX adapter: document.lm2:25812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25812)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_722bc72dad943bde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:161 (libcss: css_stylesheet_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-161) · [LMX adapter: document.lm2:25812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25812)

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25786)

  Determine whether quirky parsing was used on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25786):**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
  ```

  **C implementation:** [stylesheet.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-540)

  Source: [stylesheet.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-533) · [stylesheet.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-156) · [LMX adapter: document.lm2:25777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25777)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8643f22bc690e4db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:156 (libcss: css_stylesheet_used_quirks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-156) · [LMX adapter: document.lm2:25777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25777)

<a id="purpose-selection"></a>
## Style selection and cascade

After style selection, computed accessors read resolved properties: sizing, layout, colors and text. Inheritance and style composition are handled separately from CSS parsing.

### Layout and sizing

| Arguments | Meaning and use |
| --- | --- |
| `style`, `root` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx`, `available_px`, `px_out` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25831)

  **Call shape [`css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25831):**

  ```lm2
  document\css\libcss\css_computed_align_content(input_style)
  ```

  **C implementation:** [computed.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1200)

  Source: [computed.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-496) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c9b9ba8bac8023fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:496 (libcss: css_computed_align_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-496) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25836)

  **Call shape [`css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25836):**

  ```lm2
  document\css\libcss\css_computed_align_items(input_style)
  ```

  **C implementation:** [computed.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1205)

  Source: [computed.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-499) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a8fde3542ff7b2c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:499 (libcss: css_computed_align_items)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-499) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25841)

  **Call shape [`css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25841):**

  ```lm2
  document\css\libcss\css_computed_align_self(input_style)
  ```

  **C implementation:** [computed.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1210)

  Source: [computed.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-502) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c6be7d348fd6cbec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:502 (libcss: css_computed_align_self)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-502) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25276)

  **Call shape [`css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25276):**

  ```lm2
  document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  **C implementation:** [computed.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-965)

  Source: [computed.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-380) · [LMX adapter: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0c042d9d479727f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:380 (libcss: css_computed_background_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-380) · [LMX adapter: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24883)

  **Call shape [`css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24883):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(input_style input_color)
  ```

  **C implementation:** [computed.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-659)

  Source: [computed.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-219) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b268fa4c85a36298).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:219 (libcss: css_computed_border_bottom_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-219) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25856)

  **Call shape [`css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25856):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(input_style)
  ```

  **C implementation:** [computed.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1123)

  Source: [computed.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-449) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff7c95481ed2e994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:449 (libcss: css_computed_border_bottom_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-449) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24997)

  **Call shape [`css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24997):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-436)

  Source: [computed.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-171) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3d86e28379dbba51).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:171 (libcss: css_computed_border_bottom_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-171) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25861)

  **Call shape [`css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25861):**

  ```lm2
  document\css\libcss\css_computed_border_collapse(input_style)
  ```

  **C implementation:** [computed.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-729)

  Source: [computed.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-265) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f1ab169b2c491612).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:265 (libcss: css_computed_border_collapse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-265) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24889)

  **Call shape [`css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24889):**

  ```lm2
  document\css\libcss\css_computed_border_left_color(input_style input_color)
  ```

  **C implementation:** [computed.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-665)

  Source: [computed.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-223) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd9814eeea6c655a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:223 (libcss: css_computed_border_left_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-223) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25866)

  **Call shape [`css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25866):**

  ```lm2
  document\css\libcss\css_computed_border_left_style(input_style)
  ```

  **C implementation:** [computed.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1128)

  Source: [computed.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-452) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7c4b48a30bf906b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:452 (libcss: css_computed_border_left_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-452) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L25005)

  **Call shape [`css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L25005):**

  ```lm2
  document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-442)

  Source: [computed.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-175) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7686248e1008f84b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:175 (libcss: css_computed_border_left_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-175) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24895)

  **Call shape [`css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24895):**

  ```lm2
  document\css\libcss\css_computed_border_right_color(input_style input_color)
  ```

  **C implementation:** [computed.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-653)

  Source: [computed.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-215) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3de720b500d46295).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:215 (libcss: css_computed_border_right_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-215) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25871)

  **Call shape [`css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25871):**

  ```lm2
  document\css\libcss\css_computed_border_right_style(input_style)
  ```

  **C implementation:** [computed.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1118)

  Source: [computed.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-446) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e5a624529e0d35da).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:446 (libcss: css_computed_border_right_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-446) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L25013)

  **Call shape [`css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L25013):**

  ```lm2
  document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-430)

  Source: [computed.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-167) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_87179eb7351cd6b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:167 (libcss: css_computed_border_right_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-167) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25287)

  **Call shape [`css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25287):**

  ```lm2
  document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  **C implementation:** [computed.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-364)

  Source: [computed.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-126) · [LMX adapter: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8614575738748f5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:126 (libcss: css_computed_border_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-126) · [LMX adapter: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24901)

  **Call shape [`css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24901):**

  ```lm2
  document\css\libcss\css_computed_border_top_color(input_style input_color)
  ```

  **C implementation:** [computed.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-647)

  Source: [computed.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-211) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_907c27bafcd5e22a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:211 (libcss: css_computed_border_top_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-211) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25876)

  **Call shape [`css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25876):**

  ```lm2
  document\css\libcss\css_computed_border_top_style(input_style)
  ```

  **C implementation:** [computed.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1113)

  Source: [computed.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-443) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fb978c63ada390a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:443 (libcss: css_computed_border_top_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-443) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L25021)

  **Call shape [`css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L25021):**

  ```lm2
  document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-424)

  Source: [computed.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-163) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d9c0a2fd9a8f56e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:163 (libcss: css_computed_border_top_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-163) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L25028)

  **Call shape [`css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L25028):**

  ```lm2
  document\css\libcss\css_computed_bottom(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-560)

  Source: [computed.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-203) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4b8122c60dbd7531).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:203 (libcss: css_computed_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-203) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25881)

  **Call shape [`css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25881):**

  ```lm2
  document\css\libcss\css_computed_box_sizing(input_style)
  ```

  **C implementation:** [computed.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-671)

  Source: [computed.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-227) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ba6ba5a12f344b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:227 (libcss: css_computed_box_sizing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-227) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25906)

  **Call shape [`css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25906):**

  ```lm2
  document\css\libcss\css_computed_clear(input_style)
  ```

  **C implementation:** [computed.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-887)

  Source: [computed.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-330) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bcdcad5b71b006f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:330 (libcss: css_computed_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-330) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25299)

  **Call shape [`css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25299):**

  ```lm2
  document\css\libcss\css_computed_column_count(input_style input_column_count)
  ```

  **C implementation:** [computed.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-987)

  Source: [computed.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-394) · [LMX adapter: document.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25292)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_555951df40efa7cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:394 (libcss: css_computed_column_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-394) · [LMX adapter: document.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25292)

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25911)

  **Call shape [`css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25911):**

  ```lm2
  document\css\libcss\css_computed_column_fill(input_style)
  ```

  **C implementation:** [computed.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-993)

  Source: [computed.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-398) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7925b92ceb40ab97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:398 (libcss: css_computed_column_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-398) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L25036)

  **Call shape [`css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L25036):**

  ```lm2
  document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-998)

  Source: [computed.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-401) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_39044cf8c064c97d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:401 (libcss: css_computed_column_gap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-401) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24913)

  **Call shape [`css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24913):**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(input_style input_color)
  ```

  **C implementation:** [computed.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1010)

  Source: [computed.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-405) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_37b6a1339cb0672d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:405 (libcss: css_computed_column_rule_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-405) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25916)

  **Call shape [`css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25916):**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(input_style)
  ```

  **C implementation:** [computed.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1022)

  Source: [computed.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-409) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cf069582bf9726bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:409 (libcss: css_computed_column_rule_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-409) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L25044)

  **Call shape [`css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L25044):**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1027)

  Source: [computed.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-412) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51bbe120cad17832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:412 (libcss: css_computed_column_rule_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-412) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25921)

  **Call shape [`css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25921):**

  ```lm2
  document\css\libcss\css_computed_column_span(input_style)
  ```

  **C implementation:** [computed.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1041)

  Source: [computed.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-416) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_929e9fa2233bf63e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:416 (libcss: css_computed_column_span)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-416) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L25052)

  **Call shape [`css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L25052):**

  ```lm2
  document\css\libcss\css_computed_column_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1046)

  Source: [computed.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-419) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd4f832aa4197d4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:419 (libcss: css_computed_column_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-419) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24809)

  **Call shape [`css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24809):**

  ```lm2
  document\css\libcss\css_computed_display(input_style input_root)
  ```

  **C implementation:** [computed.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1052)

  Source: [computed.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-427) · [LMX adapter: document.lm2:24802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24802)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f2e12e301a92e3fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:427 (libcss: css_computed_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-427) · [LMX adapter: document.lm2:24802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24802)

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25931)

  **Call shape [`css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25931):**

  ```lm2
  document\css\libcss\css_computed_display_static(input_style)
  ```

  **C implementation:** [computed.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1092)

  Source: [computed.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-430) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d28df76be62e36d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:430 (libcss: css_computed_display_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-430) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L25060)

  **Call shape [`css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L25060):**

  ```lm2
  document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1215)

  Source: [computed.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-505) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0a51c432d9732be4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:505 (libcss: css_computed_flex_basis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-505) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25941)

  **Call shape [`css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25941):**

  ```lm2
  document\css\libcss\css_computed_flex_direction(input_style)
  ```

  **C implementation:** [computed.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1221)

  Source: [computed.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-510) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ec9c11a060b2f9f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:510 (libcss: css_computed_flex_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-510) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24954)

  **Call shape [`css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24954):**

  ```lm2
  document\css\libcss\css_computed_flex_grow(input_style input_number)
  ```

  **C implementation:** [computed.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1226)

  Source: [computed.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-513) · [LMX adapter: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6b451636e7a028d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:513 (libcss: css_computed_flex_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-513) · [LMX adapter: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24960)

  **Call shape [`css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24960):**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(input_style input_number)
  ```

  **C implementation:** [computed.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1232)

  Source: [computed.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-517) · [LMX adapter: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d88d157253acfde2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:517 (libcss: css_computed_flex_shrink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-517) · [LMX adapter: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25946)

  **Call shape [`css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25946):**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(input_style)
  ```

  **C implementation:** [computed.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1238)

  Source: [computed.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-521) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_180e044cf9db5661).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:521 (libcss: css_computed_flex_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-521) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25951)

  **Call shape [`css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25951):**

  ```lm2
  document\css\libcss\css_computed_float(input_style)
  ```

  **C implementation:** [computed.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-826)

  Source: [computed.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-310) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2f2045241c1ad7c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:310 (libcss: css_computed_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-310) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L25075)

  **Call shape [`css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L25075):**

  ```lm2
  document\css\libcss\css_computed_height(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-676)

  Source: [computed.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-230) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d601333ca5cdb21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:230 (libcss: css_computed_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-230) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25971)

  **Call shape [`css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25971):**

  ```lm2
  document\css\libcss\css_computed_justify_content(input_style)
  ```

  **C implementation:** [computed.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1243)

  Source: [computed.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-524) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b34dc0eb3875bba6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:524 (libcss: css_computed_justify_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-524) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L25082)

  **Call shape [`css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L25082):**

  ```lm2
  document\css\libcss\css_computed_left(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-598)

  Source: [computed.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-207) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0e15381201183947).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:207 (libcss: css_computed_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-207) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25100)

  **Call shape [`css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25100):**

  ```lm2
  document\css\libcss\css_computed_line_height(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-682)

  Source: [computed.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-234) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d4c1d50bbda43084).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:234 (libcss: css_computed_line_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-234) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25976)

  **Call shape [`css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25976):**

  ```lm2
  document\css\libcss\css_computed_list_style_position(input_style)
  ```

  **C implementation:** [computed.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1163)

  Source: [computed.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-473) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3feeb693ea11d685).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:473 (libcss: css_computed_list_style_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-473) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25108)

  **Call shape [`css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25108):**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-712)

  Source: [computed.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-254) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d850f76876251c6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:254 (libcss: css_computed_margin_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-254) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25116)

  **Call shape [`css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25116):**

  ```lm2
  document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-718)

  Source: [computed.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-258) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_11bf1fa480f71350).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:258 (libcss: css_computed_margin_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-258) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25124)

  **Call shape [`css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25124):**

  ```lm2
  document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-706)

  Source: [computed.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-250) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_427ee470c36d7a2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:250 (libcss: css_computed_margin_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-250) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25132)

  **Call shape [`css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25132):**

  ```lm2
  document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-700)

  Source: [computed.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-246) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d80a55932e4195f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:246 (libcss: css_computed_margin_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-246) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25140)

  **Call shape [`css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25140):**

  ```lm2
  document\css\libcss\css_computed_max_height(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-744)

  Source: [computed.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-274) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_251e5b2d31c3aa2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:274 (libcss: css_computed_max_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-274) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25148)

  **Call shape [`css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25148):**

  ```lm2
  document\css\libcss\css_computed_max_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-750)

  Source: [computed.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-278) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_21467ef9da445572).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:278 (libcss: css_computed_max_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-278) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25156)

  **Call shape [`css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25156):**

  ```lm2
  document\css\libcss\css_computed_min_height(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-844)

  Source: [computed.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-319) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_86b67ba2c7176de2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:319 (libcss: css_computed_min_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-319) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25164)

  **Call shape [`css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25164):**

  ```lm2
  document\css\libcss\css_computed_min_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-863)

  Source: [computed.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-323) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56d680a3572bfb45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:323 (libcss: css_computed_min_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-323) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25310)

  **Call shape [`css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25310):**

  ```lm2
  document\css\libcss\css_computed_order(input_style input_order)
  ```

  **C implementation:** [computed.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1248)

  Source: [computed.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-527) · [LMX adapter: document.lm2:25303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25303)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2149a281cbf7803f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:527 (libcss: css_computed_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-527) · [LMX adapter: document.lm2:25303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25303)

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25172)

  **Call shape [`css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25172):**

  ```lm2
  document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-351)

  Source: [computed.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-122) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51fa364151477df3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:122 (libcss: css_computed_outline_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-122) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25991)

  **Call shape [`css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25991):**

  ```lm2
  document\css\libcss\css_computed_overflow_x(input_style)
  ```

  **C implementation:** [computed.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-916)

  Source: [computed.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-349) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_14a1395eb7095fc1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:349 (libcss: css_computed_overflow_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-349) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25996)

  **Call shape [`css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25996):**

  ```lm2
  document\css\libcss\css_computed_overflow_y(input_style)
  ```

  **C implementation:** [computed.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-921)

  Source: [computed.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-352) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d00ac3da1001fdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:352 (libcss: css_computed_overflow_y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-352) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25180)

  **Call shape [`css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25180):**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-904)

  Source: [computed.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-341) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea28883186608fb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:341 (libcss: css_computed_padding_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-341) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25188)

  **Call shape [`css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25188):**

  ```lm2
  document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-910)

  Source: [computed.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-345) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_157eff0bf3c8a666).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:345 (libcss: css_computed_padding_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-345) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25196)

  **Call shape [`css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25196):**

  ```lm2
  document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-898)

  Source: [computed.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-337) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a47d359787ba5b78).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:337 (libcss: css_computed_padding_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-337) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25204)

  **Call shape [`css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25204):**

  ```lm2
  document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-892)

  Source: [computed.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-333) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b0c98a5cfe15718).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:333 (libcss: css_computed_padding_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-333) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L26016)

  **Call shape [`css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L26016):**

  ```lm2
  document\css\libcss\css_computed_position(input_style)
  ```

  **C implementation:** [computed.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-926)

  Source: [computed.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-355) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3608aea2c7af298e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:355 (libcss: css_computed_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-355) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25211)

  **Call shape [`css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25211):**

  ```lm2
  document\css\libcss\css_computed_right(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-511)

  Source: [computed.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-199) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0d0092a1c6adbca3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:199 (libcss: css_computed_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-199) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L26026)

  **Call shape [`css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L26026):**

  ```lm2
  document\css\libcss\css_computed_text_align(input_style)
  ```

  **C implementation:** [computed.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1168)

  Source: [computed.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-476) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_89fa87ae5ebce5b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:476 (libcss: css_computed_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-476) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25233)

  **Call shape [`css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25233):**

  ```lm2
  document\css\libcss\css_computed_top(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-472)

  Source: [computed.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-195) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_853c7b6b9ea19a1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:195 (libcss: css_computed_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-195) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25241)

  **Call shape [`css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25241):**

  ```lm2
  document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-412)

  Source: [computed.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-155) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cc009cefda557394).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:155 (libcss: css_computed_vertical_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-155) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25248)

  **Call shape [`css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25248):**

  ```lm2
  document\css\libcss\css_computed_width(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-807)

  Source: [computed.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-304) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_596a5dc5062839e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:304 (libcss: css_computed_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-304) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24865)

  Get the width property value in device pixels.

  **Result:** CSS_WIDTH_SET or CSS_WIDTH_AUTO.

  **Call shape [`css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24865):**

  ```lm2
  document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
  ```

  <a id="worked-capi_e0caeb8b00940f70"></a>
  **LMX example · `css_computed_width_px`**

  Compare the result of `css_computed_width_px` with a threshold of 16, including the boundary.

  ```lm2
  uint8_t: measured := document\css\libcss\css_computed_width_px(style unit_ctx available_px px_out)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  note: If available_px is set to a negative number (invalid) then,
  if the computation would have required a valid available
  width, it will return CSS_WIDTH_AUTO.

  This will resolve `calc()` expressions to used values.

  </details>

  **C implementation:** [computed.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-756)

  Source: [computed.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-282) · [LMX adapter: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852) · [computed.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-298) · [LMX adapter: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0caeb8b00940f70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:298 (libcss: css_computed_width_px)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-298) · [LMX adapter: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852)

### Backgrounds, borders and visibility

| Arguments | Meaning and use |
| --- | --- |
| `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `color`, `opacity`, `z_index` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25846)

  **Call shape [`css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25846):**

  ```lm2
  document\css\libcss\css_computed_background_attachment(input_style)
  ```

  **C implementation:** [computed.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-724)

  Source: [computed.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-262) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff8701bf1d5f9499).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:262 (libcss: css_computed_background_attachment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-262) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24877)

  **Call shape [`css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24877):**

  ```lm2
  document\css\libcss\css_computed_background_color(input_style input_color)
  ```

  **C implementation:** [computed.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-688)

  Source: [computed.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-238) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5f8197c9547d4fe0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:238 (libcss: css_computed_background_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-238) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25388)

  **Call shape [`css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25388):**

  ```lm2
  document\css\libcss\css_computed_background_image(input_style input_url)
  ```

  **C implementation:** [computed.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-448)

  Source: [computed.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-179) · [LMX adapter: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1d46a1f8f2615577).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:179 (libcss: css_computed_background_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-179) · [LMX adapter: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25851)

  **Call shape [`css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25851):**

  ```lm2
  document\css\libcss\css_computed_background_repeat(input_style)
  ```

  **C implementation:** [computed.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-882)

  Source: [computed.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-327) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6f14260b77dd80e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:327 (libcss: css_computed_background_repeat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-327) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24907)

  **Call shape [`css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24907):**

  ```lm2
  document\css\libcss\css_computed_color(input_style input_color)
  ```

  **C implementation:** [computed.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-454)

  Source: [computed.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-183) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_077db7f2875e6d82).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:183 (libcss: css_computed_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-183) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24943)

  **Call shape [`css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24943):**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
  ```

  **C implementation:** [computed.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-937)

  Source: [computed.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-362) · [LMX adapter: document.lm2:24936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24936)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_706627dc2811a6e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:362 (libcss: css_computed_fill_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-362) · [LMX adapter: document.lm2:24936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24936)

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24971)

  **Call shape [`css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24971):**

  ```lm2
  document\css\libcss\css_computed_opacity(input_style input_opacity)
  ```

  **C implementation:** [computed.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-931)

  Source: [computed.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-358) · [LMX adapter: document.lm2:24964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24964)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_73b45efb3af53c48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:358 (libcss: css_computed_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-358) · [LMX adapter: document.lm2:24964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24964)

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24919)

  **Call shape [`css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24919):**

  ```lm2
  document\css\libcss\css_computed_outline_color(input_style input_color)
  ```

  **C implementation:** [computed.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-345)

  Source: [computed.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-119) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_03bd466568cbad08).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:119 (libcss: css_computed_outline_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-119) · [LMX adapter: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25986)

  **Call shape [`css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25986):**

  ```lm2
  document\css\libcss\css_computed_outline_style(input_style)
  ```

  **C implementation:** [computed.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1143)

  Source: [computed.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-461) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f4337afff33c482a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:461 (libcss: css_computed_outline_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-461) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24982)

  **Call shape [`css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24982):**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
  ```

  **C implementation:** [computed.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-943)

  Source: [computed.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-366) · [LMX adapter: document.lm2:24975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24975)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_132ec53bd8cd6762).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:366 (libcss: css_computed_stroke_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-366) · [LMX adapter: document.lm2:24975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24975)

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L26046)

  **Call shape [`css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L26046):**

  ```lm2
  document\css\libcss\css_computed_visibility(input_style)
  ```

  <a id="worked-capi_98aec801991de0e3"></a>
  **LMX example · `css_computed_visibility`**

  Compare the result of `css_computed_visibility` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := document\css\libcss\css_computed_visibility(style)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [computed.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1158)

  Source: [computed.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-470) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_98aec801991de0e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:470 (libcss: css_computed_visibility)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-470) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25343)

  **Call shape [`css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25343):**

  ```lm2
  document\css\libcss\css_computed_z_index(input_style input_z_index)
  ```

  **C implementation:** [computed.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-694)

  Source: [computed.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-242) · [LMX adapter: document.lm2:25336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25336)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baf343d3301bd45c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:242 (libcss: css_computed_z_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-242) · [LMX adapter: document.lm2:25336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25336)

### Fonts and text

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `names` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `result`, `results`, `media` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25406)

  **Call shape [`css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25406):**

  ```lm2
  document\css\libcss\css_computed_font_family(input_style input_names)
  ```

  **C implementation:** [computed.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1107)

  Source: [computed.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-439) · [LMX adapter: document.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25399)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8fbe70a866e2a503).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:439 (libcss: css_computed_font_family)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-439) · [LMX adapter: document.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25399)

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L25068)

  **Call shape [`css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L25068):**

  ```lm2
  document\css\libcss\css_computed_font_size(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-418)

  Source: [computed.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-159) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0ecc82770deb999).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:159 (libcss: css_computed_font_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-159) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956)

  **Call shape [`css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956):**

  ```lm2
  document\css\libcss\css_computed_font_style(input_style)
  ```

  **C implementation:** [computed.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-839)

  Source: [computed.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-316) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d5f03bac5f2ed943).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:316 (libcss: css_computed_font_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-316) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25961)

  **Call shape [`css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25961):**

  ```lm2
  document\css\libcss\css_computed_font_variant(input_style)
  ```

  **C implementation:** [computed.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1097)

  Source: [computed.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-433) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ed42d0741c6d2334).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:433 (libcss: css_computed_font_variant)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-433) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25966)

  **Call shape [`css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25966):**

  ```lm2
  document\css\libcss\css_computed_font_weight(input_style)
  ```

  **C implementation:** [computed.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1133)

  Source: [computed.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-455) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cfd99f8008d17782).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:455 (libcss: css_computed_font_weight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-455) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25092)

  *************************************************************************** Property accessors * ****************************************************************************

  **Call shape [`css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25092):**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-339)

  Source: [computed.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-334) · [computed.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-111) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_978188605ba42988).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:115 (libcss: css_computed_letter_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-115) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L26031)

  **Call shape [`css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L26031):**

  ```lm2
  document\css\libcss\css_computed_text_decoration(input_style)
  ```

  **C implementation:** [computed.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1102)

  Source: [computed.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-436) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8b6397b6cfb44710).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:436 (libcss: css_computed_text_decoration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-436) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25226)

  **Call shape [`css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25226):**

  ```lm2
  document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-954)

  Source: [computed.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-373) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_16ed1c995a3faf6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:373 (libcss: css_computed_text_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-373) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L26036)

  **Call shape [`css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L26036):**

  ```lm2
  document\css\libcss\css_computed_text_transform(input_style)
  ```

  **C implementation:** [computed.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-949)

  Source: [computed.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-370) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b10913bf6b5f5a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:370 (libcss: css_computed_text_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-370) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L26051)

  **Call shape [`css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L26051):**

  ```lm2
  document\css\libcss\css_computed_white_space(input_style)
  ```

  **C implementation:** [computed.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-960)

  Source: [computed.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-377) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bc15e74a25dbe04c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:377 (libcss: css_computed_white_space)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-377) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25256)

  **Call shape [`css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25256):**

  ```lm2
  document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-371)

  Source: [computed.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-131) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45aac5a3de0e3522).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:131 (libcss: css_computed_word_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-131) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L26056)

  **Call shape [`css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L26056):**

  ```lm2
  document\css\libcss\css_computed_writing_mode(input_style)
  ```

  **C implementation:** [computed.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-377)

  Source: [computed.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-313) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2075d58ced58983f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:313 (libcss: css_computed_writing_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-313) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25553)

  Search a selection context for defined font faces

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25553):**

  ```lm2
  document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
  ```

  **C implementation:** [select.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1567)

  Source: [select.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1557) · [select.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-228) · [LMX adapter: document.lm2:25538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25538)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d55caf1b0213847).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:228 (libcss: css_select_font_faces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-228) · [LMX adapter: document.lm2:25538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25538)

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26136)

  Destroy a font-face result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26136):**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(input_results)
  ```

  <a id="worked-capi_a40eaf1db7860b35"></a>
  **LMX example · `css_select_font_faces_results_destroy`**

  Call `css_select_font_faces_results_destroy` once and compare the status with the one expected for this case.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_select_font_faces_results_destroy(results)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [select.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1676)

  Source: [select.c:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1670) · [select.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-233) · [LMX adapter: document.lm2:26129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26129)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a40eaf1db7860b35).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:233 (libcss: css_select_font_faces_results_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-233) · [LMX adapter: document.lm2:26129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26129)

### Selection, composition and other properties

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `value`, `rect`, `content` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25886)

  **Call shape [`css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25886):**

  ```lm2
  document\css\libcss\css_computed_break_after(input_style)
  ```

  **C implementation:** [computed.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-972)

  Source: [computed.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-385) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_939a37f458ac393b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:385 (libcss: css_computed_break_after)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-385) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25891)

  **Call shape [`css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25891):**

  ```lm2
  document\css\libcss\css_computed_break_before(input_style)
  ```

  **C implementation:** [computed.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-977)

  Source: [computed.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-388) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e3a8cdddc8394cea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:388 (libcss: css_computed_break_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-388) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25896)

  **Call shape [`css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25896):**

  ```lm2
  document\css\libcss\css_computed_break_inside(input_style)
  ```

  **C implementation:** [computed.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-982)

  Source: [computed.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-391) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b7198fe807ac25b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:391 (libcss: css_computed_break_inside)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-391) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25901)

  **Call shape [`css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25901):**

  ```lm2
  document\css\libcss\css_computed_caption_side(input_style)
  ```

  **C implementation:** [computed.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-734)

  Source: [computed.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-268) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2626f68cec4561a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:268 (libcss: css_computed_caption_side)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-268) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24931)

  **Call shape [`css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24931):**

  ```lm2
  document\css\libcss\css_computed_clip(input_style input_rect)
  ```

  **C implementation:** [computed.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-400)

  Source: [computed.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-147) · [LMX adapter: document.lm2:24924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24924)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45910c35c48ad55a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:147 (libcss: css_computed_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-147) · [LMX adapter: document.lm2:24924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24924)

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25356)

  **Call shape [`css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25356):**

  ```lm2
  document\css\libcss\css_computed_content(input_style input_content)
  ```

  **C implementation:** [computed.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-406)

  Source: [computed.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-151) · [LMX adapter: document.lm2:25348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25348)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a11fe91bde69df2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:151 (libcss: css_computed_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-151) · [LMX adapter: document.lm2:25348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25348)

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25369)

  **Call shape [`css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25369):**

  ```lm2
  document\css\libcss\css_computed_counter_increment(input_style input_counters)
  ```

  **C implementation:** [computed.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-382)

  Source: [computed.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-135) · [LMX adapter: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3949bd2169abdc6a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:135 (libcss: css_computed_counter_increment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-135) · [LMX adapter: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25376)

  **Call shape [`css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25376):**

  ```lm2
  document\css\libcss\css_computed_counter_reset(input_style input_counters)
  ```

  **C implementation:** [computed.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-388)

  Source: [computed.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-139) · [LMX adapter: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e473c445e6b32615).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:139 (libcss: css_computed_counter_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-139) · [LMX adapter: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25429)

  **Call shape [`css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25429):**

  ```lm2
  document\css\libcss\css_computed_cursor(input_style input_urls)
  ```

  **C implementation:** [computed.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-394)

  Source: [computed.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-143) · [LMX adapter: document.lm2:25422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25422)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1555b9cfa5e0d0bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:143 (libcss: css_computed_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-143) · [LMX adapter: document.lm2:25422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25422)

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25926)

  **Call shape [`css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25926):**

  ```lm2
  document\css\libcss\css_computed_direction(input_style)
  ```

  **C implementation:** [computed.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-739)

  Source: [computed.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-271) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f0c2dc39f3745dc3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:271 (libcss: css_computed_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-271) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25936)

  **Call shape [`css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25936):**

  ```lm2
  document\css\libcss\css_computed_empty_cells(input_style)
  ```

  **C implementation:** [computed.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-821)

  Source: [computed.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-307) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b4efa8165fab9328).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:307 (libcss: css_computed_empty_cells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-307) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24797)

  Format a value into a text string controled by a list style

  **Result:** CSS_OK on success and the buffer and format_length updated

  **Call shape [`css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24797):**

  ```lm2
  document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface defined in select.h

  </details>

  **C implementation:** [format_list_style.c:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1192)

  Source: [format_list_style.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1191) · [computed.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-92) · [LMX adapter: document.lm2:24781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24781)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e25444f6455746ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:104 (libcss: css_computed_format_list_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-104) · [LMX adapter: document.lm2:24781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24781)

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25394)

  **Call shape [`css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25394):**

  ```lm2
  document\css\libcss\css_computed_list_style_image(input_style input_url)
  ```

  **C implementation:** [computed.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-460)

  Source: [computed.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-187) · [LMX adapter: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7b19aecef074f4ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:187 (libcss: css_computed_list_style_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-187) · [LMX adapter: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25981)

  **Call shape [`css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25981):**

  ```lm2
  document\css\libcss\css_computed_list_style_type(input_style)
  ```

  **C implementation:** [computed.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1138)

  Source: [computed.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-458) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5acda1e1e09c6338).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:458 (libcss: css_computed_list_style_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-458) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25321)

  **Call shape [`css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25321):**

  ```lm2
  document\css\libcss\css_computed_orphans(input_style input_orphans)
  ```

  **C implementation:** [computed.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1188)

  Source: [computed.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-488) · [LMX adapter: document.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25314)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d524ffb05f9a8af6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:488 (libcss: css_computed_orphans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-488) · [LMX adapter: document.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25314)

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L26001)

  **Call shape [`css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L26001):**

  ```lm2
  document\css\libcss\css_computed_page_break_after(input_style)
  ```

  **C implementation:** [computed.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1173)

  Source: [computed.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-479) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e373f21ebf9cd16c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:479 (libcss: css_computed_page_break_after)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-479) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L26006)

  **Call shape [`css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L26006):**

  ```lm2
  document\css\libcss\css_computed_page_break_before(input_style)
  ```

  **C implementation:** [computed.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1178)

  Source: [computed.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-482) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_daecb92acb9cc04b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:482 (libcss: css_computed_page_break_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-482) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L26011)

  **Call shape [`css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L26011):**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(input_style)
  ```

  **C implementation:** [computed.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1183)

  Source: [computed.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-485) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85d1ac9ba3169d73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:485 (libcss: css_computed_page_break_inside)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-485) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25418)

  **Call shape [`css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25418):**

  ```lm2
  document\css\libcss\css_computed_quotes(input_style input_quotes)
  ```

  **C implementation:** [computed.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-466)

  Source: [computed.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-191) · [LMX adapter: document.lm2:25410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25410)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_168e069844c55cc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:191 (libcss: css_computed_quotes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-191) · [LMX adapter: document.lm2:25410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25410)

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25218)

  **Call shape [`css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25218):**

  ```lm2
  document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
  ```

  **C implementation:** [computed.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1004)

  Source: [computed.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-423) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_77daa26727cc4206).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:423 (libcss: css_computed_row_gap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-423) · [LMX adapter: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24776)

  Compose two computed styles

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24776):**

  ```lm2
  document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `parent` is a fully composed style (thus has no inherited properties)

  </details>

  **C implementation:** [computed.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-296)

  Source: [computed.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-283) · [computed.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-82) · [LMX adapter: document.lm2:24762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24762)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ea89517dc21e917).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:82 (libcss: css_computed_style_compose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-82) · [LMX adapter: document.lm2:24762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24762)

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L26112)

  Destroy a computed style

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L26112):**

  ```lm2
  document\css\libcss\css_computed_style_destroy(input_style)
  ```

  **C implementation:** [computed.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-107)

  Source: [computed.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-101) · [computed.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-80) · [LMX adapter: document.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e1188fc0ff751cdc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:80 (libcss: css_computed_style_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-80) · [LMX adapter: document.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26105)

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L26021)

  **Call shape [`css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L26021):**

  ```lm2
  document\css\libcss\css_computed_table_layout(input_style)
  ```

  **C implementation:** [computed.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1148)

  Source: [computed.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-464) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_441e9ecffe40cfe9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:464 (libcss: css_computed_table_layout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-464) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L26041)

  **Call shape [`css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L26041):**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(input_style)
  ```

  **C implementation:** [computed.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1153)

  Source: [computed.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-467) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cccaefa3af2bbf9c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:467 (libcss: css_computed_unicode_bidi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-467) · [LMX adapter: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25332)

  **Call shape [`css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25332):**

  ```lm2
  document\css\libcss\css_computed_widows(input_style input_widows)
  ```

  **C implementation:** [computed.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1194)

  Source: [computed.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-492) · [LMX adapter: document.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25325)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_637bcd8095608069).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:492 (libcss: css_computed_widows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-492) · [LMX adapter: document.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25325)

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25675)

  Handle libcss_node_data on DOM changes/deletion.

  **Result:** CSS_OK on success, or appropriate error otherwise

  **Call shape [`css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25675):**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a DOM node is deleted, if it has libcss_node_data, call with
  action CSS_NODE_DELETED, to ensure the libcss_node_data is not leaked.
  Does not call handler->set_libcss_node_data.

  When a DOM node is modified, if the node has libcss_node_data,
  call with CSS_NODE_MODIFIED.  This will result in a call to
  handler->set_libcss_node_data for the node.

  When a DOM node's ancestors are modified, if the node has libcss_node_data,
  call with CSS_NODE_ANCESTORS_MODIFIED.  This will result in a call to
  handler->set_libcss_node_data for the node.

  When a DOM node with libcss_node_data is cloned, and its ancestors are
  also clones, call with CSS_NODE_CLONED.  This will result in a call to
  handler->set_libcss_node_data for the clone node.

  Exported function documented in public select.h header.

  </details>

  **C implementation:** [select.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-184)

  Source: [select.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-183) · [select.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-171) · [LMX adapter: document.lm2:25658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25658)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1a90a59527bc0641).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:198 (libcss: css_libcss_node_data_handler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-198) · [LMX adapter: document.lm2:25658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25658)

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26193)

  Create a selection context

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26193):**

  ```lm2
  document\css\libcss\css_select_ctx_create(input_result)
  ```

  <a id="worked-capi_515eca50da17d0ac"></a>
  **LMX example · `css_select_ctx_create`**

  Call `css_select_ctx_create` once and compare the status with the one expected for this case.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_select_ctx_create(givenResult)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [select.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-240)

  Source: [select.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-234) · [select.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-202) · [LMX adapter: document.lm2:26186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26186)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_515eca50da17d0ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:202 (libcss: css_select_ctx_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-202) · [LMX adapter: document.lm2:26186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26186)

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26124)

  Destroy a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26124):**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(input_ctx)
  ```

  **C implementation:** [select.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-276)

  Source: [select.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-270) · [select.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-203) · [LMX adapter: document.lm2:26117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_162b0915aa5af4bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:203 (libcss: css_select_ctx_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-203) · [LMX adapter: document.lm2:26117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26117)

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25623)

  Get a default style, e.g. for an implied element's anonymous box

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape [`css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25623):**

  ```lm2
  document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
  ```

  **C implementation:** [select.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-507)

  Source: [select.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-498) · [select.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-218) · [LMX adapter: document.lm2:25610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25610)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_df18c02f84a02de1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:218 (libcss: css_select_default_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-218) · [LMX adapter: document.lm2:25610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25610)

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26148)

  Destroy a selection result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape [`css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26148):**

  ```lm2
  document\css\libcss\css_select_results_destroy(input_results)
  ```

  **C implementation:** [select.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1540)

  Source: [select.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1534) · [select.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-226) · [LMX adapter: document.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26141)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d24c22db59b6570).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:226 (libcss: css_select_results_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-226) · [LMX adapter: document.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26141)

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25533)

  Select a style for the given node

  **Result:** CSS_OK on success, appropriate error otherwise.

  In computing the style, no reference is made to the parent node's
  style. Therefore, the resultant computed style is not ready for
  immediate use, as some properties may be marked as inherited.
  Use css_computed_style_compose() to obtain a fully computed style.

  This two-step approach to style computation is designed to allow
  the client to store the partially computed style and efficiently
  update the fully computed style for a node when layout changes.

  **Call shape [`css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25533):**

  ```lm2
  document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
  ```

  **C implementation:** [select.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1255)

  Source: [select.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1233) · [select.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-221) · [LMX adapter: document.lm2:25508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25508)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0675c075dbb701ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:221 (libcss: css_select_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-221) · [LMX adapter: document.lm2:25508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25508)

<a id="purpose-properties"></a>
## Properties and values

A font face describes a font family and its available sources. Unit conversions relate CSS values to device dimensions using the required scale information.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `device_dpi`, `css_pixels`, `device_pixels` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | A font face and its sources: index selects a source, location returns its address and font_family returns the family name. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25457)

  Get the number of potential src locations for a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25457):**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
  ```

  <a id="worked-capi_fd7a9b136d1567cb"></a>
  **LMX example · `css_font_face_count_srcs`**

  Call `css_font_face_count_srcs` once and compare the status with the one expected for this case.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_font_face_count_srcs(font_face count)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [font_face.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-152)

  Source: [font_face.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-144) · [font_face.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-60) · [LMX adapter: document.lm2:25448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fd7a9b136d1567cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L26069)

  Get the style of font for a font-face.

  **Result:** The style, as a css_font_style_e

  **Call shape [`css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L26069):**

  ```lm2
  document\css\libcss\css_font_face_font_style(input_font_face)
  ```

  **C implementation:** [font_face.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-128)

  Source: [font_face.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-122) · [font_face.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-72) · [LMX adapter: document.lm2:26061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26061)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_724490157bf9407c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L26077)

  Get the weight of font for a font-face.

  **Result:** The style, as a css_font_weight_e

  **Call shape [`css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L26077):**

  ```lm2
  document\css\libcss\css_font_face_font_weight(input_font_face)
  ```

  **C implementation:** [font_face.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-139)

  Source: [font_face.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-133) · [font_face.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-73) · [LMX adapter: document.lm2:26061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26061)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_da5eb3a56742f09f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25443)

  Get a font-face's font-family name

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25443):**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
  ```

  **C implementation:** [font_face.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-111)

  Source: [font_face.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-103) · [font_face.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-56) · [LMX adapter: document.lm2:25434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25434)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1371fe5a009f8cf8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25489)

  Get a specific src location from a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25489):**

  ```lm2
  document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
  ```

  **C implementation:** [font_face.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-171)

  Source: [font_face.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-162) · [font_face.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-62) · [LMX adapter: document.lm2:25478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25478)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fc871ceb124df683).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L26089)

  Get the format of font for a font-face src.

  **Result:** The format, if specified

  **Call shape [`css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L26089):**

  ```lm2
  document\css\libcss\css_font_face_src_format(input_src)
  ```

  **C implementation:** [font_face.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-223)

  Source: [font_face.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-217) · [font_face.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-70) · [LMX adapter: document.lm2:26082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26082)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3972ad1227ba508b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25473)

  Get the location for a font-face src.

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape [`css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25473):**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(input_src input_location)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The type of location (local or URL) can be gathered from
  css_font_face_src_location_type, and the format of font (if specified)
  from css_font_face_src_format.

  </details>

  **C implementation:** [font_face.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-194)

  Source: [font_face.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-182) · [font_face.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-65) · [LMX adapter: document.lm2:25462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25462)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a9810ee4e1dd79d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L26100)

  Get the location type for a font-face src.

  **Result:** The location type

  **Call shape [`css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L26100):**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(input_src)
  ```

  **C implementation:** [font_face.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-211)

  Source: [font_face.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-205) · [font_face.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-68) · [LMX adapter: document.lm2:26093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26093)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b31beab700c08902).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24431)

  Convert css pixels to physical pixels.

  **Result:** Length in device pixels.

  **Call shape [`css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24431):**

  ```lm2
  document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
  ```

  **Implementation in header:** [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85) · [LMX adapter: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422)

  Source: [unit.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-78) · [LMX adapter: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422) · [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85) · [LMX adapter: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d0b443b616874540).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24444)

  Convert device pixels to css pixels.

  **Result:** Length in css pixels.

  **Call shape [`css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24444):**

  ```lm2
  document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
  ```

  **Implementation in header:** [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99) · [LMX adapter: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)

  Source: [unit.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-92) · [LMX adapter: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435) · [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99) · [LMX adapter: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c3a1d57d79f9b47b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24827)

  Convert a length to points (pt).

  **Result:** A length in points.

  **Call shape [`css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24827):**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Exported function, documented in libcss/unit.h.

  </details>

  **C implementation:** [unit.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-119)

  Source: [unit.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-118) · [unit.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-106) · [LMX adapter: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f95ceeafdd355ee3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24837)

  Convert a length to CSS pixels.

  **Result:** A length in CSS pixels.

  **Call shape [`css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24837):**

  ```lm2
  document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Exported function, documented in libcss/unit.h.

  </details>

  **C implementation:** [unit.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-338)

  Source: [unit.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-337) · [unit.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-121) · [LMX adapter: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e74ac8ef874528e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24847)

  Convert a length to device pixels.

  **Result:** A length in device pixels.

  **Call shape [`css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24847):**

  ```lm2
  document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Exported function, documented in libcss/unit.h.

  </details>

  **C implementation:** [unit.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-358)

  Source: [unit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-357) · [unit.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-136) · [LMX adapter: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56f39ee9b76e6ffc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

<a id="purpose-resources"></a>
## Contexts and resources

libcss numbers use fixed-point representation. Integer or float conversion creates that representation; arithmetic operations preserve its scale.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Fixed-point arithmetic operands or a conversion value. Error is passed to the CSS error-text function. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24455)

  **Call shape [`css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24455):**

  ```lm2
  document\css\libcss\css_add_fixed(input_x input_y)
  ```

  **Implementation in header:** [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  Source: [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_315cb96c839b6e83).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24461)

  **Call shape [`css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24461):**

  ```lm2
  document\css\libcss\css_divide_fixed(input_x input_y)
  ```

  **Implementation in header:** [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  Source: [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baa366239306685c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24565)

  Convert a libcss error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape [`css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24565):**

  ```lm2
  document\css\libcss\css_error_to_string(input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a LibCSS error code to a string

  </details>

  **C implementation:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

  Source: [errors.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-12) · [errors.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=en#line-32) · [LMX adapter: document.lm2:24558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24558)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2565fef9f27072d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24483)

  **Call shape [`css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24483):**

  ```lm2
  document\css\libcss\css_float_to_fixed(input_a)
  ```

  **Implementation in header:** [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94) · [LMX adapter: document.lm2:24478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24478)

  Source: [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94) · [LMX adapter: document.lm2:24478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24478)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_eb8f485296e358af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24493)

  **Call shape [`css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24493):**

  ```lm2
  document\css\libcss\css_int_to_fixed(input_a)
  ```

  **Implementation in header:** [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81) · [LMX adapter: document.lm2:24488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24488)

  Source: [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81) · [LMX adapter: document.lm2:24488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d727ee68b3b0352c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24467)

  **Call shape [`css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24467):**

  ```lm2
  document\css\libcss\css_multiply_fixed(input_x input_y)
  ```

  **Implementation in header:** [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  Source: [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e27868817aafe0c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24587)

  Round a css_fixed value to the nearest whole number.

  **Result:** The value rounded to a whole number.

  **Call shape [`css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24587):**

  ```lm2
  document\css\libcss\css_round_fixed(input_value)
  ```

  <a id="worked-capi_a6202453d30e45bb"></a>
  **LMX example · `css_round_fixed`**

  Collect the inputs of `css_round_fixed` in one method description.

  ```lm2
  ReadCssRoundFixed:
      document\css\libcss\css_fixed: givenValue
      return: document\css\libcss\css_fixed
      run:
          return: document\css\libcss\css_round_fixed(givenValue)
  ```

  Calling `run` yields a `css_fixed` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Values within 0.5 of F_MAX are rounded down to avoid overflow.

  </details>

  **Implementation in header:** [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165) · [LMX adapter: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580)

  Source: [fpmath.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-157) · [LMX adapter: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580) · [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165) · [LMX adapter: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a6202453d30e45bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24473)

  **Call shape [`css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24473):**

  ```lm2
  document\css\libcss\css_subtract_fixed(input_x input_y)
  ```

  **Implementation in header:** [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  Source: [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42) · [LMX adapter: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85192469cad7a517).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)

<a id="example-capi_d727ee68b3b0352c"></a>
### LMX example · `css_int_to_fixed`

Represent 2 for CSS layout using a fixed-point number with ten fractional bits.

```lm2
FixedCssValue:
    return: document\css\libcss\css_fixed
    run:
        const: int: whole := 2
        return: document\css\libcss\css_int_to_fixed(whole)
```

One unit contains 1024 steps, so 2 is encoded as integer 2048.

[`css_int_to_fixed`](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d727ee68b3b0352c) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L60)

**Practical examples**

- [Load a stylesheet and add it to the cascade](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#scenario-more_data_css_stylesheet)
