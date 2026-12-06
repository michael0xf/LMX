# CSS styles

CSS styles — the LibCSS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\css`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibCSS | [Help](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22559) | Parse and select CSS using fixed-point numeric representations for supported CSS values. |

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

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L23680)

  Append a stylesheet to a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(ctx := input_ctx; sheet := input_sheet; origin := input_origin; media := input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dc9481c01608de7d).

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L23792)

  Count the number of top-level sheets in a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(ctx := input_ctx; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e44b4587256a2cb8).

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L23730)

  Retrieve a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(ctx := input_ctx; index := input_index; sheet := input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_68e8cb54a596970c).

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L23700)

  Insert a stylesheet into a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(ctx := input_ctx; sheet := input_sheet; index := input_index; origin := input_origin; media := input_media)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_af5f0b8f85d20410).

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L23714)

  Remove a sheet from a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(ctx := input_ctx; sheet := input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_273e3251e86975fa).

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L23871)

  Append source data to a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(sheet := input_sheet; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c524fac499dafeeb).

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L23642)

  Create a stylesheet

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters,
  CSS_NOMEM on memory exhaustion

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_create(params := input_params; stylesheet := input_stylesheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d68065ab8641ff8).

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L24034)

  Flag that the last of a stylesheet's data has been seen

  **Result:** CSS_OK on success,
  CSS_IMPORTS_PENDING if there are imports pending,
  appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(sheet := input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5b28013e80c753).

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L24041)

  Destroy a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(sheet := input_sheet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea5c46202801267a).

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L23898)

  Get disabled status of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(sheet := input_sheet; disabled := input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5dd3193ae10b4656).

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L23925)

  Retrieve the language level of a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(sheet := input_sheet; level := input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9715894bede9ee21).

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L23842)

  Retrieve the title associated with a stylesheet

  **Result:** CSS_Ok on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(sheet := input_sheet; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_48c7077751189a02).

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L23855)

  Retrieve the URL associated with a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(sheet := input_sheet; url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_dcd5aaa34bbe30e6).

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L23946)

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

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(parent := input_parent; url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bfa6e43f326a21d8).

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L23885)

  Determine whether quirky parsing was permitted on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(sheet := input_sheet; allowed := input_allowed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e9f2366b60474298).

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L24023)

  Register an imported stylesheet with its parent

  **Result:** CSS_OK on success,
  CSS_INVALID if there are no outstanding imports,
  appropriate error otherwise.

  Ownership of the imported stylesheet is retained by the client.

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(parent := input_parent; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2b5c74fa3e4286fb).

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L23828)

  Set a stylesheet's disabled state

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(sheet := input_sheet; disabled := input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_9c46cefc8d04c715).

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L23960)

  Determine the memory-resident size of a stylesheet

  **Result:** CSS_OK on success.

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_size(sheet := input_sheet; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_722bc72dad943bde).

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L23911)

  Determine whether quirky parsing was used on a stylesheet

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(sheet := input_sheet; quirks := input_quirks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8643f22bc690e4db).

<a id="purpose-selection"></a>
## Style selection and cascade

After style selection, computed accessors read resolved properties: sizing, layout, colors and text. Inheritance and style composition are handled separately from CSS parsing.

### Layout and sizing

| Arguments | Meaning and use |
| --- | --- |
| `style`, `root` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx`, `available_px`, `px_out` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L22591)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_align_content(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c9b9ba8bac8023fa).

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L22596)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_align_items(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a8fde3542ff7b2c5).

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L22601)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_align_self(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c6be7d348fd6cbec).

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L23280)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_background_position(style := input_style; hlength := input_hlength; hunit := input_hunit; vlength := input_vlength; vunit := input_vunit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0c042d9d479727f9).

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L23409)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b268fa4c85a36298).

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L22616)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff7c95481ed2e994).

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L22999)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3d86e28379dbba51).

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L22621)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_collapse(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f1ab169b2c491612).

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L23415)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_left_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd9814eeea6c655a).

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L22626)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_left_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7c4b48a30bf906b8).

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L23006)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_left_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7686248e1008f84b).

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L23421)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_right_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3de720b500d46295).

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L22631)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_right_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e5a624529e0d35da).

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L23013)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_right_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_87179eb7351cd6b1).

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L23289)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_spacing(style := input_style; hlength := input_hlength; hunit := input_hunit; vlength := input_vlength; vunit := input_vunit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8614575738748f5b).

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L23427)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_top_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_907c27bafcd5e22a).

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L22636)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_top_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fb978c63ada390a3).

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L23020)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_border_top_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d9c0a2fd9a8f56e2).

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L23027)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_bottom(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4b8122c60dbd7531).

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L22641)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_box_sizing(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ba6ba5a12f344b9).

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L22666)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_clear(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bcdcad5b71b006f5).

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L23508)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_count(style := input_style; column_count := input_column_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_555951df40efa7cf).

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L22671)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_fill(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7925b92ceb40ab97).

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L23034)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_gap(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_39044cf8c064c97d).

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L23439)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_37b6a1339cb0672d).

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L22676)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cf069582bf9726bf).

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L23041)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51bbe120cad17832).

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L22681)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_span(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_929e9fa2233bf63e).

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L23048)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_column_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bd4f832aa4197d4c).

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L23391)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_display(style := input_style; root := input_root)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f2e12e301a92e3fd).

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L22691)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_display_static(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d28df76be62e36d).

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L23055)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_flex_basis(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0a51c432d9732be4).

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L22701)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_flex_direction(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ec9c11a060b2f9f7).

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L23468)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_flex_grow(style := input_style; number := input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6b451636e7a028d7).

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L23474)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(style := input_style; number := input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d88d157253acfde2).

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L22706)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_180e044cf9db5661).

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L22711)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_float(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2f2045241c1ad7c0).

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L23069)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_height(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2d601333ca5cdb21).

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L22731)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_justify_content(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b34dc0eb3875bba6).

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L23076)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_left(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0e15381201183947).

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L23092)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_line_height(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d4c1d50bbda43084).

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L22736)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_list_style_position(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3feeb693ea11d685).

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L23099)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d850f76876251c6f).

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L23106)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_margin_left(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_11bf1fa480f71350).

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L23113)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_margin_right(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_427ee470c36d7a2b).

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L23120)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_margin_top(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d80a55932e4195f6).

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L23127)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_max_height(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_251e5b2d31c3aa2d).

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L23134)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_max_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_21467ef9da445572).

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L23141)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_min_height(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_86b67ba2c7176de2).

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L23148)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_min_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56d680a3572bfb45).

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L23519)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_order(style := input_style; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2149a281cbf7803f).

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L23155)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_outline_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_51fa364151477df3).

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L22751)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_overflow_x(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_14a1395eb7095fc1).

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L22756)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_overflow_y(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d00ac3da1001fdf).

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L23162)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ea28883186608fb6).

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L23169)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_padding_left(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_157eff0bf3c8a666).

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L23176)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_padding_right(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a47d359787ba5b78).

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L23183)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_padding_top(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b0c98a5cfe15718).

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L22776)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_position(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3608aea2c7af298e).

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L23190)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_right(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0d0092a1c6adbca3).

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L22786)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_text_align(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_89fa87ae5ebce5b1).

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L23211)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_top(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_853c7b6b9ea19a1f).

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L23218)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_vertical_align(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cc009cefda557394).

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L23225)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_width(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_596a5dc5062839e0).

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L22964)

  Get the width property value in device pixels.

  **Result:** CSS_WIDTH_SET or CSS_WIDTH_AUTO.

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_width_px(style := input_style; unit_ctx := input_unit_ctx; available_px := input_available_px; px_out := input_px_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0caeb8b00940f70).

### Backgrounds, borders and visibility

| Arguments | Meaning and use |
| --- | --- |
| `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `color`, `opacity`, `z_index` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L22606)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_background_attachment(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ff8701bf1d5f9499).

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L23403)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_background_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5f8197c9547d4fe0).

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L23244)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_background_image(style := input_style; url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1d46a1f8f2615577).

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L22611)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_background_repeat(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_6f14260b77dd80e3).

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L23433)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_077db7f2875e6d82).

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L23457)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(style := input_style; fill_opacity := input_fill_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_706627dc2811a6e4).

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L23485)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_opacity(style := input_style; opacity := input_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_73b45efb3af53c48).

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L23445)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_outline_color(style := input_style; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_03bd466568cbad08).

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L22746)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_outline_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f4337afff33c482a).

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L23496)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(style := input_style; stroke_opacity := input_stroke_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_132ec53bd8cd6762).

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L22806)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_visibility(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_98aec801991de0e3).

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L23552)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_z_index(style := input_style; z_index := input_z_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baf343d3301bd45c).

### Fonts and text

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `names` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `result`, `results`, `media` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L23319)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_font_family(style := input_style; names := input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8fbe70a866e2a503).

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L23062)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_font_size(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e0ecc82770deb999).

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L22716)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_font_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d5f03bac5f2ed943).

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L22721)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_font_variant(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_ed42d0741c6d2334).

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22726)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_font_weight(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cfd99f8008d17782).

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L23085)

  *************************************************************************** Property accessors * ****************************************************************************

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_978188605ba42988).

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L22791)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_text_decoration(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8b6397b6cfb44710).

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L23204)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_text_indent(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_16ed1c995a3faf6f).

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L22796)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_text_transform(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5b10913bf6b5f5a0).

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L22811)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_white_space(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_bc15e74a25dbe04c).

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L23232)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_word_spacing(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45aac5a3de0e3522).

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L22816)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_writing_mode(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2075d58ced58983f).

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L23662)

  Search a selection context for defined font faces

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_font_faces(ctx := input_ctx; media := input_media; unit_ctx := input_unit_ctx; font_family := input_font_family; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_4d55caf1b0213847).

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L23996)

  Destroy a font-face result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(results := input_results)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a40eaf1db7860b35).

### Selection, composition and other properties

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `value`, `rect`, `content` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L22646)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_break_after(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_939a37f458ac393b).

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L22651)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_break_before(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e3a8cdddc8394cea).

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22656)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_break_inside(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b7198fe807ac25b6).

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L22661)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_caption_side(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2626f68cec4561a0).

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L22946)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_clip(style := input_style; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_45910c35c48ad55a).

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L23262)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_content(style := input_style; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a11fe91bde69df2b).

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L23301)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_counter_increment(style := input_style; counters := input_counters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3949bd2169abdc6a).

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L23307)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_counter_reset(style := input_style; counters := input_counters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e473c445e6b32615).

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L23341)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_cursor(style := input_style; urls := input_urls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1555b9cfa5e0d0bc).

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L22686)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_direction(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f0c2dc39f3745dc3).

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L22696)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_empty_cells(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b4efa8165fab9328).

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L22985)

  Format a value into a text string controled by a list style

  **Result:** CSS_OK on success and the buffer and format_length updated

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_format_list_style(style := input_style; value := input_value; buffer := input_buffer; buffer_length := input_buffer_length; format_length := input_format_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e25444f6455746ef).

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L23250)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_list_style_image(style := input_style; url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_7b19aecef074f4ec).

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L22741)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_list_style_type(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_5acda1e1e09c6338).

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L23530)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_orphans(style := input_style; orphans := input_orphans)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d524ffb05f9a8af6).

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L22761)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_page_break_after(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e373f21ebf9cd16c).

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L22766)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_page_break_before(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_daecb92acb9cc04b).

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22771)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85d1ac9ba3169d73).

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L23330)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_quotes(style := input_style; quotes := input_quotes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_168e069844c55cc9).

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L23197)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_row_gap(style := input_style; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_77daa26727cc4206).

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L23570)

  Compose two computed styles

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_style_compose(parent := input_parent; child := input_child; unit_ctx := input_unit_ctx; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3ea89517dc21e917).

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L23972)

  Destroy a computed style

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_style_destroy(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e1188fc0ff751cdc).

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L22781)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_table_layout(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_441e9ecffe40cfe9).

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L22801)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_cccaefa3af2bbf9c).

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L23541)

  **Call shape:**

  ```lm2
  document\css\libcss\css_computed_widows(style := input_style; widows := input_widows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_637bcd8095608069).

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L23814)

  Handle libcss_node_data on DOM changes/deletion.

  **Result:** CSS_OK on success, or appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(handler := input_handler; action := input_action; pw := input_pw; node := input_node; clone_node := input_clone_node; libcss_node_data := input_libcss_node_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1a90a59527bc0641).

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L24053)

  Create a selection context

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_create(result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_515eca50da17d0ac).

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L23984)

  Destroy a selection context

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_162b0915aa5af4bf).

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L23778)

  Get a default style, e.g. for an implied element's anonymous box

  **Result:** CSS_OK on success, appropriate error otherwise.

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_default_style(ctx := input_ctx; handler := input_handler; pw := input_pw; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_df18c02f84a02de1).

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L24008)

  Destroy a selection result set

  **Result:** CSS_OK on success, appropriate error otherwise

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_results_destroy(results := input_results)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_8d24c22db59b6570).

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L23760)

  Select a style for the given node

  **Result:** CSS_OK on success, appropriate error otherwise.

  In computing the style, no reference is made to the parent node's
  style. Therefore, the resultant computed style is not ready for
  immediate use, as some properties may be marked as inherited.
  Use css_computed_style_compose() to obtain a fully computed style.

  This two-step approach to style computation is designed to allow
  the client to store the partially computed style and efficiently
  update the fully computed style for a node when layout changes.

  **Call shape:**

  ```lm2
  document\css\libcss\css_select_style(ctx := input_ctx; node := input_node; unit_ctx := input_unit_ctx; media := input_media; inline_style := input_inline_style; handler := input_handler; pw := input_pw; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_0675c075dbb701ff).

<a id="purpose-properties"></a>
## Properties and values

A font face describes a font family and its available sources. Unit conversions relate CSS values to device dimensions using the required scale information.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `device_dpi`, `css_pixels`, `device_pixels` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | A font face and its sources: index selects a source, location returns its address and font_family returns the family name. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L23600)

  Get the number of potential src locations for a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(font_face := input_font_face; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fd7a9b136d1567cb).

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L22884)

  Get the style of font for a font-face.

  **Result:** The style, as a css_font_style_e

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_font_style(font_face := input_font_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_724490157bf9407c).

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22891)

  Get the weight of font for a font-face.

  **Result:** The style, as a css_font_weight_e

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_font_weight(font_face := input_font_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_da5eb3a56742f09f).

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L23614)

  Get a font-face's font-family name

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(font_face := input_font_face; font_family := input_font_family)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_1371fe5a009f8cf8).

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L23586)

  Get a specific src location from a font-face

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_get_src(font_face := input_font_face; index := input_index; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_fc871ceb124df683).

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L22903)

  Get the format of font for a font-face src.

  **Result:** The format, if specified

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_src_format(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_3972ad1227ba508b).

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L23628)

  Get the location for a font-face src.

  **Result:** CSS_OK on success,
  CSS_BADPARM on bad parameters.

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(src := input_src; location := input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a9810ee4e1dd79d5).

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L22914)

  Get the location type for a font-face src.

  **Result:** The location type

  **Call shape:**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_b31beab700c08902).

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L22830)

  Convert css pixels to physical pixels.

  **Result:** Length in device pixels.

  **Call shape:**

  ```lm2
  document\css\libcss\css_unit_css2device_px(css_pixels := input_css_pixels; device_dpi := input_device_dpi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d0b443b616874540).

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L22843)

  Convert device pixels to css pixels.

  **Result:** Length in css pixels.

  **Call shape:**

  ```lm2
  document\css\libcss\css_unit_device2css_px(device_pixels := input_device_pixels; device_dpi := input_device_dpi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_c3a1d57d79f9b47b).

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L23359)

  Convert a length to points (pt).

  **Result:** A length in points.

  **Call shape:**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_f95ceeafdd355ee3).

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L23369)

  Convert a length to CSS pixels.

  **Result:** A length in CSS pixels.

  **Call shape:**

  ```lm2
  document\css\libcss\css_unit_len2css_px(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e74ac8ef874528e5).

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L23379)

  Convert a length to device pixels.

  **Result:** A length in device pixels.

  **Call shape:**

  ```lm2
  document\css\libcss\css_unit_len2device_px(style := input_style; ctx := input_ctx; length := input_length; unit := input_unit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_56f39ee9b76e6ffc).

<a id="purpose-resources"></a>
## Contexts and resources

libcss numbers use fixed-point representation. Integer or float conversion creates that representation; arithmetic operations preserve its scale.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Fixed-point arithmetic operands or a conversion value. Error is passed to the CSS error-text function. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L22854)

  **Call shape:**

  ```lm2
  document\css\libcss\css_add_fixed(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_315cb96c839b6e83).

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L22860)

  **Call shape:**

  ```lm2
  document\css\libcss\css_divide_fixed(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_baa366239306685c).

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L22569)

  Convert a libcss error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape:**

  ```lm2
  document\css\libcss\css_error_to_string(error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_2565fef9f27072d1).

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22924)

  **Call shape:**

  ```lm2
  document\css\libcss\css_float_to_fixed(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_eb8f485296e358af).

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22934)

  **Call shape:**

  ```lm2
  document\css\libcss\css_int_to_fixed(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_d727ee68b3b0352c).

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L22866)

  **Call shape:**

  ```lm2
  document\css\libcss\css_multiply_fixed(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_e27868817aafe0c4).

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L22581)

  Round a css_fixed value to the nearest whole number.

  **Result:** The value rounded to a whole number.

  **Call shape:**

  ```lm2
  document\css\libcss\css_round_fixed(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_a6202453d30e45bb).

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L22872)

  **Call shape:**

  ```lm2
  document\css\libcss\css_subtract_fixed(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#method-capi_85192469cad7a517).

<a id="example-capi_d727ee68b3b0352c"></a>
### Call template: `document\css\css_int_to_fixed`

Integer 2 becomes fixed-point payload 2048 with ten fractional bits.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_netsurf_extra_libcss_readonly_int_8569929f9f: a
        return: c.css_fixed
        run:
            return: document\css\css_int_to_fixed(a := a)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | `2` — Integer source value. |

The check expects the native result: `2048`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L59)

Test execution status: `NOT_RUN`.
