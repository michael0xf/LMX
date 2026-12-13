# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\terminal`.

A terminal combines a byte stream, screen cells and keyboard events. A line editor adds history and completion; a terminal emulator parses input and reports screen changes through callbacks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libvterm | [Help](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_libvterm.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L12222) | A virtual-terminal parser consumes byte sequences without requiring a real terminal window. |
| Isocline | [Help](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L11177) | Interactive line editing exposes small character predicates for completion and syntax classification. |

## Contents

- [Line editing, completion and history](#purpose-completion)
- [Colors and attributes](#purpose-styles)
- [Text and characters](#purpose-text)
- [Screen and output](#purpose-screen)
- [Input and events](#purpose-input)
- [Cursor and movement](#purpose-cursor)
- [Terminal session and sizes](#purpose-session)

<a id="purpose-completion"></a>
## Line editing, completion and history

The editor retains the current line and history; completion proposes continuations.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `cenv` | The current completion environment. Completion_arg returns the data supplied when registering the completer. |
| `completion`, `display`, `help`, `prefix`, `completions` | Completion is inserted text; display/help supplies its label and explanation. Completions is a NULL-terminated string array; prefix filters candidates or supplies the text being completed. |
| `delete_before`, `delete_after` | Byte counts removed before and after the cursor before inserting completion. |
| `dir_separator`, `roots`, `extensions` | Filename completion takes semicolon-separated directory and extension lists. Dir_separator is appended after a completed directory; 0 disables appending. |
| `fun`, `is_word_char`, `escape_char`, `quote_chars` | Fun completes the selected word; is_word_char defines its boundaries. Qword_ex also supplies the escape character and quotes for user-entered text. |
| `cursor` | The output cursor byte position in the original text returned by completion_input. |
| `entry`, `prompt_text` | Entry is appended to history; prompt_text is the prompt before the line being read. |
| `completer`, `completer_arg`, `highlighter`, `highlighter_arg` | Completion and highlighting handlers for one readline_ex call, with their associated data. |
| `s`, `pos`, `is_token_char`, `tokens` | The input string and token byte position. Is_token_char defines permitted characters; tokens is a NULL-terminated list of strings to test. |

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11662)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11662):**

  ```lm2
  ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` if the callback should continue trying to find more possible completions.
  If `false` is returned, the callback should try to return and not add more completions (for improved latency).

  </details>

  **C implementation:** [completions.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-274)

  Source: [isocline.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-175) · [LMX adapter: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11652) · [isocline.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-180) · [LMX adapter: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_21b85d747195a51c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:180 (isocline: ic_add_completion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-180) · [LMX adapter: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11652)

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11704)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11704):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` if the callback should continue trying to find more possible completions.
  If `false` is returned, the callback should try to return and not add more completions (for improved latency).

  </details>

  **C implementation:** [completions.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-278)

  Source: [isocline.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-182) · [LMX adapter: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11689) · [isocline.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-189) · [LMX adapter: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11689)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_786036d83e0e4089).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:189 (isocline: ic_add_completion_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-189) · [LMX adapter: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11689)

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11729)

  Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11729):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` if the callback should continue trying to find more possible completions.
  If `false` is returned, the callback should try to return and not add more completions (for improved latency).

  </details>

  **C implementation:** [completions.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-282)

  Source: [isocline.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-427) · [LMX adapter: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11709) · [isocline.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-436) · [LMX adapter: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11709)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9e8bb2abb1549007).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:436 (isocline: ic_add_completion_prim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-436) · [LMX adapter: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11709)

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11747)

  In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

  **Call shape [`ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11747):**

  ```lm2
  ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` if the callback should continue trying to find more possible completions.
  If `false` is returned, the callback should try to return and not add more completions (for improved latency).

  -------------------------------------------------------------
  Completer functions
  -------------------------------------------------------------

  </details>

  **C implementation:** [completions.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-265)

  Source: [completions.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-261) · [isocline.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-191) · [LMX adapter: ui.lm2:11734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11734)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_74fe044a4c08fee3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:197 (isocline: ic_add_completions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-197) · [LMX adapter: ui.lm2:11734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11734)

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11684)

  Complete a filename.

  **Call shape [`ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11684):**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

  </details>

  **C implementation:** [completers.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-673)

  Source: [isocline.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-199) · [LMX adapter: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11667) · [isocline.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-213) · [LMX adapter: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11667)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5905a580de9b7c96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:213 (isocline: ic_complete_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-213) · [LMX adapter: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11667)

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11792)

  Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function.

  **Call shape [`ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11792):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function.

  The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

  see: ic_complete_quoted_word() to customize the word boundary, quotes etc.

  </details>

  **C implementation:** [completers.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-126)

  Source: [isocline.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-234) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777) · [isocline.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-251) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c5092158630d737).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:251 (isocline: ic_complete_qword)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-251) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777)

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11772)

  Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

  **Call shape [`ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11772):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_complete_word() which uses the default values for `non_word_chars`, `quote_chars` and `\` for escape characters.

  </details>

  Source: [isocline.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-255) · [LMX adapter: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11752) · [isocline.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-262) · [LMX adapter: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11752)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_348e806bef8cd59e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:262 (isocline: ic_complete_qword_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-262) · [LMX adapter: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11752)

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11806)

  Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

  **Call shape [`ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11806):**

  ```lm2
  ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_complete_qword() for completing quoted and escaped tokens.

  </details>

  **C implementation:** [completers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-40)

  Source: [isocline.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-222) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777) · [isocline.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-231) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1d78493910db1d65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:231 (isocline: ic_complete_word)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-231) · [LMX adapter: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11777)

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12084)

  Get the completion argument passed to `ic_set_completer`.

  **Call shape [`ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12084):**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(input_cenv)
  ```

  **C implementation:** [completions.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-157)

  Source: [isocline.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-417) · [LMX adapter: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12077) · [isocline.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-418) · [LMX adapter: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12077)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_629408f068cd8c4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:418 (isocline: ic_completion_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-418) · [LMX adapter: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12077)

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Call form `ic_completion_input`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [isocline.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-415) · [LMX description: text_hash_extra_isocline.lmx:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:415 (isocline: ic_completion_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-415) · [LMX description: text_hash_extra_isocline.lmx:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-65)

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11200)

  Add an entry to the history

  **Call shape [`ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11200):**

  ```lm2
  ui\terminal\isocline\ic_history_add(input_entry)
  ```

  **C implementation:** [isocline.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-215)

  Source: [isocline.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-140) · [LMX adapter: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11195) · [isocline.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-141) · [LMX adapter: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11195)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_500d39e44a73e125).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:141 (isocline: ic_history_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-141) · [LMX adapter: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11195)

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12006)

  Clear the history.

  **Call shape [`ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12006):**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  **C implementation:** [isocline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-220)

  Source: [isocline.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-137) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-138) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_abff5f08250e384c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:138 (isocline: ic_history_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-138) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12013)

  Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

  **Call shape [`ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12013):**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  **C implementation:** [isocline.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-210)

  Source: [isocline.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-133) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-135) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7421b425a9a54bdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:135 (isocline: ic_history_remove_last)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-135) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11569)

  Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

  **Call shape [`ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11569):**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience: Do any of the specified tokens match?
  Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
  Ensures not to match prefixes or suffixes.
  E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0.

  </details>

  **C implementation:** [stringbuf.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1045)

  Source: [stringbuf.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1041) · [isocline.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-502) · [LMX adapter: ui.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11555)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6ec3857fc0d04bd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:506 (isocline: ic_match_any_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-506) · [LMX adapter: ui.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11555)

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11235)

  Read input from the user using rich editing abilities.

  **Result:** the heap allocated input on succes, which should be `free`d by the caller.
  Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

  If the standard input (`stdin`) has no editing capability
  (like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
  the input is read directly from the input stream up to the
  next line without editing capability.
  See also `ic_set_prompt_marker`(), `ic_style_def`()

  **Call shape [`ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11235):**

  ```lm2
  ui\terminal\isocline\ic_readline(input_prompt_text)
  ```

  <a id="worked-capi_209ce23533dedb8d"></a>
  **LMX example · `ic_readline`**

  Save the address returned by `ic_readline` and check it before accessing the data.

  ```lm2
  @char: address := ui\terminal\isocline\ic_readline(prompt_text)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_set_prompt_marker(), ic_style_def()

  </details>

  **C implementation:** [isocline.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-58)

  Source: [isocline.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-51) · [LMX adapter: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11223) · [isocline.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-64) · [LMX adapter: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11223)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_209ce23533dedb8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:64 (isocline: ic_readline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-64) · [LMX adapter: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11223)

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11589)

  ------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

  **Call shape [`ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11589):**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
  ```

  **C implementation:** [isocline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-459)

  Source: [isocline.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-455) · [isocline.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-309) · [LMX adapter: ui.lm2:11574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11574)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3452f8f3be11817e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:309 (isocline: ic_readline_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-309) · [LMX adapter: ui.lm2:11574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11574)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Permits duplicate history entries. |
| `fname`, `max_entries` | The history file and entry limit; fname = NULL disables disk persistence, while max_entries = -1 selects the default limit. |
| `delay_ms` | The delay before showing a hint, in milliseconds. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L11914)

  Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

  **Call shape [`ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L11914):**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
  ```

  <a id="worked-capi_a2e86ada4ec39d1c"></a>
  **LMX example · `ic_enable_history_duplicates`**

  Record the answer from `ic_enable_history_duplicates` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_history_duplicates(enable)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [isocline.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-200)

  Source: [isocline.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-346) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-348) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a2e86ada4ec39d1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:348 (isocline: ic_enable_history_duplicates)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-348) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

  **Call shape [`ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11402):**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
  ```

  **C implementation:** [isocline.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-253)

  Source: [isocline.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-374) · [LMX adapter: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11396) · [isocline.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-375) · [LMX adapter: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11396)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_92c9323cfd89adde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:375 (isocline: ic_set_hint_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-375) · [LMX adapter: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11396)

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11426)

  **Call shape [`ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11426):**

  ```lm2
  ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
  ```

  **C implementation:** [isocline.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-205)

  Source: [isocline.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-131) · [LMX adapter: ui.lm2:11420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11420)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_614d49baf463b821).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:131 (isocline: ic_set_history)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-131) · [LMX adapter: ui.lm2:11420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11420)

<a id="purpose-styles"></a>
## Colors and attributes

Attributes define color and appearance for output characters or screen cells.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Enables or disables isocline color output. |
| `screen`, `default_fg`, `default_bg`, `state` | The VTerm screen/state and input default foreground/background colors. |
| `index`, `col` | The palette index and new VTermColor for that entry. |

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L11888)

  Disable or enable color output (enabled by default). Returns the previous setting.

  **Call shape [`ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L11888):**

  ```lm2
  ui\terminal\isocline\ic_enable_color(input_enable)
  ```

  <a id="worked-capi_24d07236d0cdd56d"></a>
  **LMX example · `ic_enable_color`**

  Record the answer from `ic_enable_color` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_color(enable)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [isocline.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-195)

  Source: [isocline.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-342) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-344) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_24d07236d0cdd56d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:344 (isocline: ic_enable_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-344) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12694)

  Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

  **Call shape [`vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12694):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
  ```

  **C implementation:** [screen.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1172)

  Source: [vterm.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-608) · [LMX adapter: ui.lm2:12685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12685) · [vterm.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-612) · [LMX adapter: ui.lm2:12685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12685)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2cffd7d8c381b9e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12797)

  **Call shape [`vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12797):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
  ```

  **C implementation:** [pen.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-242)

  Source: [vterm.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-469) · [LMX adapter: ui.lm2:12789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12789)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_6d26dc0bcdfb03b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12784)

  **Call shape [`vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12784):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
  ```

  **C implementation:** [pen.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-257)

  Source: [vterm.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-470) · [LMX adapter: ui.lm2:12776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12776)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_487c619a32b5f535).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Closes the style region opened by ic_style_open and restores the preceding style.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12019)

  End a global style.

  **Call shape [`ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12019):**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  <a id="worked-capi_38e0ba10921e93bd"></a>
  **LMX example · `ic_style_close`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ui\terminal\isocline\ic_style_close()
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ic_style_close`.

  **C implementation:** [isocline.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-143)

  Source: [isocline.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-116) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-117) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_38e0ba10921e93bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:117 (isocline: ic_style_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-117) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def binds a name to a style description; style_open applies a description to an output region, and term_style to subsequent terminal output. |
| `foreground`, `color` | Foreground selects text or background; color is an ANSI index or 0xRRGGBB value in the matching function. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb writes VTermColor to col from idx or input RGB components from 0 to 255. |
| `screen`, `state` | Convert_color_to_rgb uses this screen/state palette and replaces col with its RGB value. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11302)

  Define or redefine a style.

  **Call shape [`ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11302):**

  ```lm2
  ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
  ```

  **C implementation:** [isocline.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-133)

  Source: [isocline.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-106) · [LMX adapter: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11294) · [isocline.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-111) · [LMX adapter: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11294)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f3f2441b053e3a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:111 (isocline: ic_style_def)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-111) · [LMX adapter: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11294)

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11209)

  Start a global style that is only reset when calling a matching ic_style_close().

  **Call shape [`ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11209):**

  ```lm2
  ui\terminal\isocline\ic_style_open(input_fmt)
  ```

  <a id="worked-capi_b111cd99f579832a"></a>
  **LMX example · `ic_style_open`**

  Count calls to `ic_style_open` while processing the next item.

  ```lm2
  if: hasItem
      ui\terminal\isocline\ic_style_open(fmt)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [isocline.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-138)

  Source: [isocline.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-113) · [LMX adapter: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11204) · [isocline.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-114) · [LMX adapter: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11204)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b111cd99f579832a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:114 (isocline: ic_style_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-114) · [LMX adapter: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11204)

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11621)

  Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

  **Call shape [`ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11621):**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
  ```

  **C implementation:** [isocline.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-440)

  Source: [isocline.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-560) · [LMX adapter: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11613) · [isocline.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-562) · [LMX adapter: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11613)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3006fe08e240fc02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:562 (isocline: ic_term_color_ansi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-562) · [LMX adapter: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11613)

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11634)

  Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

  **Call shape [`ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11634):**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
  ```

  **C implementation:** [isocline.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-447)

  Source: [isocline.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-564) · [LMX adapter: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11626) · [isocline.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-566) · [LMX adapter: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11626)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e466eb5c034acf7b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:566 (isocline: ic_term_color_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-566) · [LMX adapter: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11626)

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11311)

  Set text attributes from a style.

  **Call shape [`ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11311):**

  ```lm2
  ui\terminal\isocline\ic_term_style(input_style)
  ```

  **C implementation:** [isocline.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-408)

  Source: [isocline.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-545) · [LMX adapter: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11306) · [isocline.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-546) · [LMX adapter: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11306)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9f547aee30db0611).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:546 (isocline: ic_term_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-546) · [LMX adapter: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11306)

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12606)

  Construct a new VTermColor instance representing an indexed color with the given index.

  **Call shape [`vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12606):**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
  ```

  **Implementation in header:** [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-199) · [LMX adapter: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12599)

  Source: [vterm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-195) · [LMX adapter: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12599) · [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-199) · [LMX adapter: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12599)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_be609c042b02976e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12622)

  Constructs a new VTermColor instance representing the given RGB values.

  **Call shape [`vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12622):**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
  ```

  **Implementation in header:** [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-186) · [LMX adapter: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12611)

  Source: [vterm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-183) · [LMX adapter: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12611) · [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-186) · [LMX adapter: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12611)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_83ea1f683507bbe2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13030)

  Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

  **Call shape [`vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13030):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
  ```

  **C implementation:** [screen.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1155)

  Source: [vterm.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-602) · [LMX adapter: ui.lm2:13023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13023) · [vterm.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-606) · [LMX adapter: ui.lm2:13023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13023)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_045d2378cdbcc563).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13134)

  Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

  **Call shape [`vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13134):**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
  ```

  **C implementation:** [pen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-263)

  Source: [vterm.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-478) · [LMX adapter: ui.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13126) · [vterm.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-488) · [LMX adapter: ui.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13126)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c9ee29f273bbf0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `a`, `b`, `attr` | Two input colors to compare, or an attribute ID whose type/value is queried. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent finds a region around cell pos with matching attrs and writes its rectangle to extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State selects terminal state; outputs receive default colors, the palette color at index, or attribute value val. |

Ic_term_get_color_bits takes no arguments and returns the terminal’s supported color depth.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L11988)

  Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

  **Call shape [`ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L11988):**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - 1: monochrome (`monochrome`)
  - 3: old ANSI terminal with 8 colors, using bold for bright (`8color`/`3bit`)
  - 4: regular ANSI terminal with 16 colors.     (`16color`/`4bit`)
  - 8: terminal with ANSI 256 color palette.     (`256color`/`8bit`)
  - 24: true-color terminal with full RGB colors. (`truecolor`/`24bit`/`direct`)

  </details>

  **C implementation:** [isocline.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-414)

  Source: [isocline.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-571) · [LMX adapter: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11981) · [isocline.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-580) · [LMX adapter: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11981)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fbf6ed1ab4f53088).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:580 (isocline: ic_term_get_color_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-580) · [LMX adapter: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11981)

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13314)

  Compares two colours. Returns true if the colors are equal, false otherwise.

  **Call shape [`vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13314):**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
  ```

  <a id="worked-capi_227a9c57f3389ea0"></a>
  **LMX example · `vterm_color_is_equal`**

  Record the answer from `vterm_color_is_equal` and count true results.

  ```lm2
  int: matches := 0
  int: flag := ui\terminal\libvterm\vterm_color_is_equal(a b)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pen.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-211)

  Source: [vterm.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-205) · [LMX adapter: ui.lm2:13306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13306) · [vterm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-208) · [LMX adapter: ui.lm2:13306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13306)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_227a9c57f3389ea0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12270)

  **Call shape [`vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12270):**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(input_attr)
  ```

  **C implementation:** [vterm.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-266)

  Source: [vterm.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-618) · [LMX adapter: ui.lm2:12265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12265)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f01f95274566fd96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13046)

  **Call shape [`vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13046):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
  ```

  **C implementation:** [screen.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1127)

  Source: [vterm.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-596) · [LMX adapter: ui.lm2:13035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13035)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_683b0a4f8e541da8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13148)

  **Call shape [`vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13148):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
  ```

  **C implementation:** [pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-231)

  Source: [vterm.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-467) · [LMX adapter: ui.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e04f86b8912a23e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13121)

  **Call shape [`vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13121):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
  ```

  **C implementation:** [pen.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-237)

  Source: [vterm.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-468) · [LMX adapter: ui.lm2:13112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13112)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bf437423a05bbe50).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13094)

  **Call shape [`vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13094):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
  ```

  **C implementation:** [pen.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-551)

  Source: [vterm.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-472) · [LMX adapter: ui.lm2:13084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13084)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fa8c8c1620e2089c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-text"></a>
## Text and characters

Character operations distinguish bytes, code points and character properties.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `len` | Char_is_* tests the class of one UTF-8 character supplied as s and byte length len. |
| `s`, `pos`, `is_token_char` | Is_token identifies a token at byte position pos in s, using is_token_char to define its boundaries. |
| `vt` | The terminal whose UTF-8 mode is queried. |
| `screen`, `chars`, `len`, `rect`, `str` | Code points or UTF-8 are extracted from the screen rectangle into chars or str. Len is capacity in uint32_t elements for chars and bytes for str; the result reports required length. No terminating NUL is appended. |

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11438)

  Convenience: character class for digits (`[0-9]`).

  **Call shape [`ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11438):**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-977)

  Source: [stringbuf.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-976) · [isocline.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-479) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_431c8368cb0a34c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:480 (isocline: ic_char_is_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-480) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11445)

  Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Call shape [`ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11445):**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience: character class for filename letters (`[^ \t\r\n`@$><=;|&{(]`).

  </details>

  **C implementation:** [stringbuf.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1005)

  Source: [stringbuf.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1004) · [isocline.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-488) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4f68658d91d0157b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:489 (isocline: ic_char_is_filename_letter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-489) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11452)

  Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

  **Call shape [`ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11452):**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-984)

  Source: [stringbuf.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-983) · [isocline.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-482) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_383867abf4cdf41d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:483 (isocline: ic_char_is_hexdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-483) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11459)

  Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

  **Call shape [`ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11459):**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-998)

  Source: [stringbuf.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-997) · [isocline.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-485) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_10c607ac1a8c31d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:486 (isocline: ic_char_is_idletter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-486) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11466)

  Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

  **Call shape [`ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11466):**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-991)

  Source: [stringbuf.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-990) · [isocline.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-476) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b92b4ce8654985ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:477 (isocline: ic_char_is_letter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-477) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11473)

  Convenience: character class for non-separators.

  **Call shape [`ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11473):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-971)

  Source: [stringbuf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-970) · [isocline.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-473) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e821a131fb52d595).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:474 (isocline: ic_char_is_nonseparator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-474) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11480)

  Convenience: character class for non-whitespace `[^ \t\r\n]`.

  **Call shape [`ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11480):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
  ```

  **C implementation:** [stringbuf.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-959)

  Source: [stringbuf.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-958) · [isocline.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-465) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_179df7be17a1b099).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:466 (isocline: ic_char_is_nonwhite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-466) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11488)

  Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

  **Call shape [`ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11488):**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(input_s input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience: character class for separators `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

  </details>

  **C implementation:** [stringbuf.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-964)

  Source: [stringbuf.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-963) · [isocline.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-468) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d86adefe37be8572).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:471 (isocline: ic_char_is_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-471) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11495)

  Convenience: character class for whitespace `[ \t\r\n]`.

  **Call shape [`ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11495):**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(input_s input_len)
  ```

  <a id="worked-capi_d8ef1e0e6a226db6"></a>
  **LMX example · `ic_char_is_white`**

  Record the answer from `ic_char_is_white` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_char_is_white(s len)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [stringbuf.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-952)

  Source: [stringbuf.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-951) · [isocline.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-462) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8ef1e0e6a226db6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:463 (isocline: ic_char_is_white)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-463) · [LMX adapter: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11430)

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11531)

  Convenience: If this is a token start, return the length. Otherwise return 0.

  **Call shape [`ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11531):**

  ```lm2
  ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience: If this is a token start, returns the length (or <= 0 if not found).

  </details>

  **C implementation:** [stringbuf.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1012)

  Source: [stringbuf.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1011) · [isocline.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-492) · [LMX adapter: ui.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11521)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_bfb5c7eccd0dffdb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:493 (isocline: ic_is_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-493) · [LMX adapter: ui.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11521)

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13280)

  **Call shape [`vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13280):**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(input_vt)
  ```

  **C implementation:** [vterm.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-128)

  Source: [vterm.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-350) · [LMX adapter: ui.lm2:13275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13275)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a997d3a3397f5c92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13079)

  Neither of these functions NUL-terminate the buffer

  **Call shape [`vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13079):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
  ```

  **C implementation:** [screen.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-960)

  Source: [vterm.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-575) · [LMX adapter: ui.lm2:13067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13067) · [vterm.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-576) · [LMX adapter: ui.lm2:13067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13067)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7fa46852b5b4ab83).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13062)

  **Call shape [`vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13062):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
  ```

  **C implementation:** [screen.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-965)

  Source: [vterm.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-577) · [LMX adapter: ui.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13051)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b3d6ef158424b050).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_431c8368cb0a34c1"></a>
#### LMX example · `ic_char_is_digit`

Pass a single ASCII byte containing `7` to Isocline. Test whether it is a digit.

```lm2
IsDigit:
    const: @char: text
    return: native_bool
    run:
        long: length := 1
        return: ui\terminal\isocline\ic_char_is_digit(text length)
```

The result is true. Subtracting the code of character `0` would give numeric value 7.

[`ic_char_is_digit`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_431c8368cb0a34c1) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L67)

**Practical examples**

- [Move through UTF-8 characters](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#scenario-more_systems_isocline_utf8_positions)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `pos` | Input UTF-8 text and a byte position. Next/prev_char returns the next/previous code point’s byte position. |
| `is_token_char`, `token` | Match_token checks token equality using boundaries defined by is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar sends entered code point c to the terminal with modifier mask mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11550)

  Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

  **Call shape [`ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11550):**

  ```lm2
  ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience: Does this match the specified token?
  Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
  E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0.

  </details>

  **C implementation:** [stringbuf.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1030)

  Source: [stringbuf.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1027) · [isocline.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-495) · [LMX adapter: ui.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11536)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d6fdec3a5dc59fb4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:499 (isocline: ic_match_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-499) · [LMX adapter: ui.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11536)

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11508)

  Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

  **Call shape [`ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11508):**

  ```lm2
  ui\terminal\isocline\ic_next_char(input_s input_pos)
  ```

  **C implementation:** [stringbuf.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-926)

  Source: [isocline.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-451) · [LMX adapter: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11499) · [isocline.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-453) · [LMX adapter: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11499)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9281e5076b28b044).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:453 (isocline: ic_next_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-453) · [LMX adapter: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11499)

  <a id="scenario-more_systems_isocline_utf8_positions"></a>
  **Move through UTF-8 characters**

  The code points in “Aé猫” occupy one, two and three bytes. Ask isocline for the next and previous character boundaries.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsIsoclineUtf8Positions:
      return: int
      run:
          []char: text := "Aé猫"
          Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 0) = 1)
          Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 1) = 3)
          Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 3) = 6)
          Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 6) = -1)
          Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 6) = 3)
          Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 3) = 1)
          Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 1) = 0)
          Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 0) = -1)
          Standard\puts("UTF-8 boundaries = 0, 1, 3, 6")
          return: 0
  ```

  Forward offsets are 1, 3 and 6; backward offsets are 3, 1 and 0. Moving beyond either end returns −1.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.lm3&lang=en&ref=main#line-1)

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11516)

  ------------------------------------------------------------- String helpers -------------------------------------------------------------

  **Call shape [`ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11516):**

  ```lm2
  ui\terminal\isocline\ic_prev_char(input_s input_pos)
  ```

  <a id="worked-capi_7bf81d9788fd6f6e"></a>
  **LMX example · `ic_prev_char`**

  Compare the result of `ic_prev_char` with a reference value `expected` of the same type.

  ```lm2
  long: observed := ui\terminal\isocline\ic_prev_char(s pos)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [stringbuf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-918)

  Source: [stringbuf.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-914) · [isocline.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-449) · [LMX adapter: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11499)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7bf81d9788fd6f6e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:449 (isocline: ic_prev_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-449) · [LMX adapter: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11499)

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L12991)

  **Call shape [`vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L12991):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
  ```

  **C implementation:** [keyboard.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-7)

  Source: [vterm.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-368) · [LMX adapter: ui.lm2:12983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12983)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8ba2589fb922ce4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Vt selects the terminal; is_utf8 enables or disables UTF-8 parsing of incoming text.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L12880)

  **Upstream usage excerpt:**

  ```c
    special_end   = "}\x1b[m";
  }

  /* Size matters not for the parser */
  VTerm *vt = vterm_new(25, 80);
  vterm_set_utf8(vt, 1);
  vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
  vterm_parser_set_emit_nul(vt, true);

  int len;
  char buffer[1024];
  while((len = read(fd, buffer, sizeof(buffer))) > 0) {
    vterm_input_write(vt, buffer, len);
  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L12880):**

  ```lm2
  ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
  ```

  <a id="worked-capi_ca8bfde612dab884"></a>
  **LMX example · `vterm_set_utf8`**

  Call `vterm_set_utf8` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\terminal\libvterm\vterm_set_utf8(vt is_utf8)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [vterm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-133)

  Source: [vterm.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-351) · [LMX adapter: ui.lm2:12874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12874) · [vterm-dump.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ca8bfde612dab884).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-screen"></a>
## Screen and output

Screen state retains cells and damaged regions for application rendering.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `fmt`, `varargs`, `args` | Input text, or a format and matching values, to output. |
| `vt`, `bytes`, `len`, `buffer` | Input_write reads len incoming terminal-stream bytes. Output_read writes up to len buffered terminal-response bytes into buffer. |
| `dest`, `src`, `copycell`, `user` | Input destination/source rectangles; copycell copies individual cells and receives user. |
| `screen` | Flush_damage reports accumulated screen changes to the registered handler. |

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11272)

  **Call shape [`ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11272):**

  ```lm2
  ui\terminal\isocline\ic_print(input_s)
  ```

  **C implementation:** [isocline.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-123)

  Source: [isocline.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-92) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9da3a00da448844b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:92 (isocline: ic_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-92) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Print formatted with bbcode markup.

  **Call form `ic_printf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_print()

  </details>

  **C implementation:** [isocline.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-111)

  Source: [isocline.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-98) · [LMX description: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101) · [isocline.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-100) · [LMX description: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:100 (isocline: ic_printf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-100) · [LMX description: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101)

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11278)

  Print with bbcode markup ending with a newline.

  **Call shape [`ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11278):**

  ```lm2
  ui\terminal\isocline\ic_println(input_s)
  ```

  <a id="worked-capi_8622c71372dcb45a"></a>
  **LMX example · `ic_println`**

  Count calls to `ic_println` while processing the next item.

  ```lm2
  if: hasItem
      ui\terminal\isocline\ic_println(s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_print()

  </details>

  **C implementation:** [isocline.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-128)

  Source: [isocline.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-94) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268) · [isocline.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-96) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8622c71372dcb45a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:96 (isocline: ic_println)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-96) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12031)

  Flush the terminal output. (happens automatically on newline characters ('\n') as well).

  **Call shape [`ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12031):**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  **C implementation:** [isocline.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-371)

  Source: [isocline.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-527) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-529) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a173d8b3151bc214).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:529 (isocline: ic_term_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-529) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11601)

  Write a formatted string to the console.

  **Call shape [`ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11601):**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
  ```

  **C implementation:** [isocline.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-396)

  Source: [isocline.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-542) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594) · [isocline.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-543) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_642ef950c2bf7970).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:543 (isocline: ic_term_vwritef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-543) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594)

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11284)

  Write a string to the console (and process CSI escape sequences).

  **Call shape [`ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11284):**

  ```lm2
  ui\terminal\isocline\ic_term_write(input_s)
  ```

  **C implementation:** [isocline.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-377)

  Source: [isocline.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-531) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268) · [isocline.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-532) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4b36eaa0e0460bc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:532 (isocline: ic_term_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-532) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Write a formatted string to the console. (and process CSI escape sequences)

  **Call form `ic_term_writef`:** variadic arguments require a finite typed specialization

  **C implementation:** [isocline.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-389)

  Source: [isocline.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-538) · [LMX description: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134) · [isocline.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-540) · [LMX description: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:540 (isocline: ic_term_writef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-540) · [LMX description: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134)

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11290)

  Write a string to the console and end with a newline (and process CSI escape sequences).

  **Call shape [`ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11290):**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(input_s)
  ```

  **C implementation:** [isocline.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-383)

  Source: [isocline.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-534) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268) · [isocline.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-536) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1e4f6762a2e26e9d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:536 (isocline: ic_term_writeln)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-536) · [LMX adapter: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11268)

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11608)

  Print formatted with bbcode markup.

  **Call shape [`ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11608):**

  ```lm2
  ui\terminal\isocline\ic_vprintf(input_fmt input_args)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: ic_print

  </details>

  **C implementation:** [isocline.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-118)

  Source: [isocline.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-102) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594) · [isocline.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-104) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_204c76298c197590).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:104 (isocline: ic_vprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-104) · [LMX adapter: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11594)

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12556)

  **Call shape [`vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12556):**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
  ```

  **C implementation:** [vterm.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-374)

  Source: [vterm.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-628) · [LMX adapter: ui.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12545)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_019a709477c59251).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L12869)

  **Upstream usage excerpt:**

  ```c
  vterm_parser_set_emit_nul(vt, true);

  int len;
  char buffer[1024];
  while((len = read(fd, buffer, sizeof(buffer))) > 0) {
    vterm_input_write(vt, buffer, len);
  }

  printf("\n");

  close(fd);
  vterm_free(vt);

  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L12869):**

  ```lm2
  ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
  ```

  **C implementation:** [parser.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-111)

  Source: [vterm.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-353) · [LMX adapter: ui.lm2:12860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12860) · [vterm-dump.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=en#line-236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1c04d5e5b12cc7e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L12964)

  This too

  **Call shape [`vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L12964):**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
  ```

  **C implementation:** [vterm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-251)

  Source: [vterm.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-365) · [LMX adapter: ui.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12954) · [vterm.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-366) · [LMX adapter: ui.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12954)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2f4df65fd6cac47e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13242)

  **Call shape [`vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13242):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
  ```

  **C implementation:** [screen.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1074)

  Source: [vterm.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-570) · [LMX adapter: ui.lm2:13238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13238)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fd754292cb5c7dd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### LMX example · `vterm_input_write`

Write the three bytes `ABC` to a blank two-row, four-column terminal with the cursor at the start of the first row.

```lm2
WriteCaption:
    @ui\terminal\libvterm\VTerm: terminal
    const: @char: bytes
    return: size_t
    run:
        size_t: length := 3
        return: ui\terminal\libvterm\vterm_input_write(terminal bytes length)
```

All 3 bytes are consumed. One position remains free on the first row.

[`vterm_input_write`](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1c04d5e5b12cc7e6) · [Reference inputs](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L63) · [Call check](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L90)

**Practical examples**

- [Apply carriage return to a terminal screen](../../docs/core_catalog/bindings/help/systems_libvterm.md#scenario-more_systems_terminal_cursor)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output-buffer used, free or total byte capacity is queried. |
| `screen`, `pos`, `cell` | Get_cell reads screen cell pos and writes its description to cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13289)

  **Call shape [`vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13289):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
  ```

  **C implementation:** [vterm.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-241)

  Source: [vterm.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-362) · [LMX adapter: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13284)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bc77f92f848ea8a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13294)

  **Call shape [`vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13294):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
  ```

  **C implementation:** [vterm.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-246)

  Source: [vterm.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-363) · [LMX adapter: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13284)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1e940cdd92a9508d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13301)

  These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

  **Call shape [`vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13301):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
  ```

  <a id="worked-capi_4189fea112c1b213"></a>
  **LMX example · `vterm_output_get_buffer_size`**

  Compare the result of `vterm_output_get_buffer_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := ui\terminal\libvterm\vterm_output_get_buffer_size(vt)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [vterm.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-236)

  Source: [vterm.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-359) · [LMX adapter: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13284) · [vterm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-361) · [LMX adapter: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13284)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4189fea112c1b213).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13018)

  Copy internal to external representation of a screen cell

  **Call shape [`vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13018):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
  ```

  **C implementation:** [screen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-971)

  Source: [screen.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-970) · [vterm.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-598) · [LMX adapter: ui.lm2:13008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13008)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_785d273718067876).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output bytes are delivered to the handler. |
| `func`, `user` | The callback receives output bytes, their length and user instead of buffering those bytes for output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L12949)

  **Call shape [`vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L12949):**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
  ```

  <a id="worked-capi_fcb66b4b84a3f48b"></a>
  **LMX example · `vterm_output_set_callback`**

  Call `vterm_output_set_callback` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\terminal\libvterm\vterm_output_set_callback(vt func user)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [vterm.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-138)

  Source: [vterm.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-357) · [LMX adapter: ui.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12941)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fcb66b4b84a3f48b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-input"></a>
## Input and events

The input stream is parsed into keys, events and control sequences.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal receiving keys, mouse motion or paste boundaries. |
| `key`, `mod` | The VTermKey and modifier mask. |
| `button`, `pressed` | The mouse-button number and new state: true is pressed; false is released. |
| `row`, `col` | The input mouse position in terminal-cell rows and columns. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13214)

  **Call shape [`vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13214):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
  ```

  <a id="worked-capi_90536870260477b1"></a>
  **LMX example · `vterm_keyboard_end_paste`**

  Count calls to `vterm_keyboard_end_paste` while processing the next item.

  ```lm2
  if: hasItem
      ui\terminal\libvterm\vterm_keyboard_end_paste(vt)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [keyboard.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-222)

  Source: [vterm.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-372) · [LMX adapter: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_90536870260477b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L12855)

  **Call shape [`vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L12855):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
  ```

  **C implementation:** [keyboard.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-128)

  Source: [vterm.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-369) · [LMX adapter: ui.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f505fd0f1bb22226).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13219)

  **Call shape [`vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13219):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
  ```

  **C implementation:** [keyboard.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-216)

  Source: [vterm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-371) · [LMX adapter: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7aa2b2b1cb10b997).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L12923)

  **Call shape [`vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L12923):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
  ```

  **C implementation:** [mouse.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-73)

  Source: [vterm.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-375) · [LMX adapter: ui.lm2:12913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12913)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_efd529beb786bf8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L12908)

  **Call shape [`vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L12908):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
  ```

  **C implementation:** [mouse.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-54)

  Source: [vterm.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-374) · [LMX adapter: ui.lm2:12898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12898)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e384bf9a2a1a9ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-cursor"></a>
## Cursor and movement

The cursor defines the current position; movement operations respect line or screen dimensions.

| Arguments | Purpose and use |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move updates the rectangle by adding row and column offsets. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect moves rect contents by the given rows/columns. Moverect moves retained content; eraserect clears the exposed area; both receive user. |
| `state`, `cursorpos` | Get_cursorpos writes state’s current cursor position to cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12636)

  move a rect

  **Call shape [`vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12636):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
  ```

  **Implementation in header:** [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-58) · [LMX adapter: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12627)

  Source: [vterm.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-57) · [LMX adapter: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12627) · [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-58) · [LMX adapter: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12627)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_458aa5ed4a42d0b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12577)

  **Call shape [`vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12577):**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
  ```

  **C implementation:** [vterm.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-305)

  Source: [vterm.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-621) · [LMX adapter: ui.lm2:12561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12561)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fccd963344d5302c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13160)

  **Call shape [`vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13160):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
  ```

  <a id="worked-capi_34ca528ffcc31c4e"></a>
  **LMX example · `vterm_state_get_cursorpos`**

  Count calls to `vterm_state_get_cursorpos` while processing the next item.

  ```lm2
  if: hasItem
      ui\terminal\libvterm\vterm_state_get_cursorpos(state cursorpos)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [state.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2139)

  Source: [vterm.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-466) · [LMX adapter: ui.lm2:13153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13153)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_34ca528ffcc31c4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-session"></a>
## Terminal session and sizes

A session connects streams, screen dimensions and handling callbacks.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `henv`, `pos`, `count`, `style` | The highlighting environment and input span starting at byte position pos. A nonnegative count supplies its byte length; style describes the span’s formatting. |
| `input`, `formatted` | Formatted contains the same input text with style markup added. Removing markup must recover the original text. |
| `s`, `prefix` | The input string and prefix to test; strdup creates a copy of s. |
| `cenv` | Stop_completing checks whether enough candidates have been found and the search should finish. |
| `enable` | Enables or disables terminal bold, italic, reverse or underline styling. |
| `builder`, `vt` | Builder describes a new VTerm; obtain_screen/state retrieves the screen or state of an existing vt. |
| `a`, `b`, `r`, `p` | Input positions to compare, or rectangle r and position p for a containment test. |
| `state`, `mask`, `frag` | State receives focus notifications or sends a selection. Mask selects the selection kind; frag holds bytes and first/last-fragment flags. |

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L11998)

  ------------------------------------------------------------- Interface -------------------------------------------------------------

  **Call shape [`ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L11998):**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  **C implementation:** [isocline.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-153)

  Source: [isocline.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-149) · [isocline.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-595) · [LMX adapter: ui.lm2:11991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11991)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_f93fe91368a8df4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:595 (isocline: ic_async_stop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-595) · [LMX adapter: ui.lm2:11991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11991)

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11839)

  Set the style of characters starting at position `pos`.

  **Call shape [`ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11839):**

  ```lm2
  ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
  ```

  **C implementation:** [highlight.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-106)

  Source: [isocline.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-283) · [LMX adapter: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11828) · [isocline.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-284) · [LMX adapter: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11828)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9741ce80f92e34e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:284 (isocline: ic_highlight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-284) · [LMX adapter: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11828)

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11823)

  Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

  **Call shape [`ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11823):**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
  ```

  **C implementation:** [highlight.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-111)

  Source: [isocline.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-290) · [LMX adapter: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11811) · [isocline.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-294) · [LMX adapter: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11811)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d7f50b7bf1ecd77c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:294 (isocline: ic_highlight_formatted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-294) · [LMX adapter: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11811)

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11257)

  Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

  **Call shape [`ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11257):**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
  ```

  **C implementation:** [common.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-103)

  Source: [isocline.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-458) · [LMX adapter: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11249) · [isocline.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-459) · [LMX adapter: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11249)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_641e05dcd89c8be1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:459 (isocline: ic_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-459) · [LMX adapter: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11249)

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11264)

  Convenience: does a string `s` starts with a given `prefix` ?

  **Call shape [`ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11264):**

  ```lm2
  ui\terminal\isocline\ic_starts_with(input_s input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------
  String matching
  -------------------------------------------------------------

  </details>

  **C implementation:** [common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-80)

  Source: [common.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-76) · [isocline.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-455) · [LMX adapter: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11249)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687d1351069a49c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:456 (isocline: ic_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-456) · [LMX adapter: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11249)

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12073)

  Do we already have enough completions and should we return if possible? (for improved latency)

  **Call shape [`ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12073):**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(input_cenv)
  ```

  <a id="worked-capi_5c9430ea973b3a65"></a>
  **LMX example · `ic_stop_completing`**

  Record the answer from `ic_stop_completing` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_stop_completing(cenv)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [completions.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-165)

  Source: [isocline.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-423) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059) · [isocline.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-424) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c9430ea973b3a65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:424 (isocline: ic_stop_completing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-424) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059)

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11245)

  Duplicate a string using the current memory allocator.

  **Call shape [`ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11245):**

  ```lm2
  ui\terminal\isocline\ic_strdup(input_s)
  ```

  **C implementation:** [isocline.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-344)

  Source: [isocline.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-618) · [LMX adapter: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11239) · [isocline.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-619) · [LMX adapter: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11239)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_cbe84f70431e3246).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:619 (isocline: ic_strdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-619) · [LMX adapter: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11239)

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L11944)

  Set text attribute to bold.

  **Call shape [`ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L11944):**

  ```lm2
  ui\terminal\isocline\ic_term_bold(input_enable)
  ```

  **C implementation:** [isocline.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-420)

  Source: [isocline.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-548) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939) · [isocline.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-549) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_28cc46224cff211a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:549 (isocline: ic_term_bold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-549) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12025)

  Call this when done with the terminal functions.

  **Call shape [`ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12025):**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  **C implementation:** [isocline.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-365)

  Source: [isocline.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-524) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-525) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e446d263db9c2f4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:525 (isocline: ic_term_done)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-525) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L11950)

  Set text attribute to italic.

  **Call shape [`ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L11950):**

  ```lm2
  ui\terminal\isocline\ic_term_italic(input_enable)
  ```

  **C implementation:** [isocline.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-430)

  Source: [isocline.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-554) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939) · [isocline.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-555) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_29f3f8112c79c04e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:555 (isocline: ic_term_italic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-555) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L11956)

  Set text attribute to reverse video.

  **Call shape [`ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L11956):**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(input_enable)
  ```

  **C implementation:** [isocline.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-435)

  Source: [isocline.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-557) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939) · [isocline.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-558) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e1e6569a5de43718).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:558 (isocline: ic_term_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-558) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L11962)

  Set text attribute to underline.

  **Call shape [`ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L11962):**

  ```lm2
  ui\terminal\isocline\ic_term_underline(input_enable)
  ```

  **C implementation:** [isocline.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-425)

  Source: [isocline.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-551) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939) · [isocline.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-552) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_726446a333202550).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:552 (isocline: ic_term_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-552) · [LMX adapter: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11939)

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13326)

  A handy macro for defaulting values out of builder fields

  **Call shape [`vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13326):**

  ```lm2
  ui\terminal\libvterm\vterm_build(input_builder)
  ```

  **C implementation:** [vterm.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-51)

  Source: [vterm.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-48) · [vterm.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-338) · [LMX adapter: ui.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13319)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f1bdb717b32b3dfe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13192)

  **Call shape [`vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13192):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(input_vt)
  ```

  **C implementation:** [screen.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1021)

  Source: [vterm.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-546) · [LMX adapter: ui.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13187)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1a9f4034070d4c76).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13201)

  **Call shape [`vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13201):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(input_vt)
  ```

  **C implementation:** [state.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2059)

  Source: [vterm.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-457) · [LMX adapter: ui.lm2:13196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13196)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_d1da4cd62d5f5846).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12363)

  order points by on-screen flow order

  **Call shape [`vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12363):**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
  ```

  **Implementation in header:** [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-38) · [LMX adapter: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12355)

  Source: [vterm.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-37) · [LMX adapter: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12355) · [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-38) · [LMX adapter: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_e5cf20a7d347d0f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12540)

  true if the rect contains the point

  **Call shape [`vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12540):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
  ```

  **Implementation in header:** [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-51) · [LMX adapter: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12532)

  Source: [vterm.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-50) · [LMX adapter: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12532) · [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-51) · [LMX adapter: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12532)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_eaa1e66a9ccf2476).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13265)

  **Call shape [`vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13265):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(input_state)
  ```

  **C implementation:** [state.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2239)

  Source: [vterm.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-474) · [LMX adapter: ui.lm2:13261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13261)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_faf312a9966e23c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13270)

  **Call shape [`vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13270):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(input_state)
  ```

  **C implementation:** [state.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2245)

  Source: [vterm.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-475) · [LMX adapter: ui.lm2:13261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13261)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a14240399b2d9956).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12750)

  **Call shape [`vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12750):**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
  ```

  **C implementation:** [state.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2268)

  Source: [vterm.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-493) · [LMX adapter: ui.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12742)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_28bf56124e7472eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Enables the named isocline setting: completion, hints, multiline input, highlighting or bracket behavior. |
| `completer`, `arg`, `highlighter` | The default completion/highlighting handler and its call data. |
| `brace_pairs`, `prompt_marker`, `continuation_prompt_marker` | A string of bracket pairs, or markers for initial and continuation prompt lines. |
| `initial_delay_ms`, `followup_delay_ms` | Escape-sequence read delays in milliseconds: waiting after ESC and between subsequent bytes. |
| `vt`, `callbacks`, `user`, `screen`, `fallbacks`, `state` | The VTerm object and its callback table; fallbacks handles unrecognized sequences. User is passed to the selected handlers. |
| `emit`, `altscreen`, `reflow`, `bold_is_highbright` | Emit passes NUL to the parser handler; altscreen enables the alternate screen, reflow rewraps lines on resizing, and bold_is_highbright uses bright colors for bold text. |
| `size` | VTermDamageSize selects how screen-change reports are merged: cells, rows or larger regions. |
| `buffer`, `buflen` | The selection-transfer work buffer and its byte capacity. |
| `prop`, `val` | Set_termprop takes a property ID and an input value of the matching type. |

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L11863)

  Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

  **Call shape [`ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L11863):**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(input_enable)
  ```

  **C implementation:** [isocline.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-225)

  Source: [isocline.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-350) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-353) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8b28f10be45f8b3b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:353 (isocline: ic_enable_auto_tab)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-353) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L11870)

  Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

  **Call shape [`ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L11870):**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(input_enable)
  ```

  **C implementation:** [isocline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-190)

  Source: [isocline.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-337) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-340) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80c8c2b51174a179).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:340 (isocline: ic_enable_beep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-340) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L11876)

  Enable automatic brace insertion (enabled by default).

  **Call shape [`ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L11876):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
  ```

  **C implementation:** [isocline.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-300)

  Source: [isocline.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-395) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-396) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e8b4777b3c3a90ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:396 (isocline: ic_enable_brace_insertion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-396) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L11882)

  Enable highlighting of matching braces (and error highlight unmatched braces).`

  **Call shape [`ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L11882):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(input_enable)
  ```

  **C implementation:** [isocline.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-281)

  Source: [isocline.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-388) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-389) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_15dd6f79bd8d6688).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:389 (isocline: ic_enable_brace_matching)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-389) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L11894)

  Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

  **Call shape [`ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L11894):**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(input_enable)
  ```

  **C implementation:** [isocline.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-232)

  Source: [isocline.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-355) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-357) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_622cbac067f022e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:357 (isocline: ic_enable_completion_preview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-357) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11901)

  Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

  **Call shape [`ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11901):**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(input_enable)
  ```

  **C implementation:** [isocline.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-267)

  Source: [isocline.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-377) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-380) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2a95c471382a3a05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:380 (isocline: ic_enable_highlight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-380) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L11908)

  Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

  **Result:** the previous setting.

  **Call shape [`ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L11908):**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(input_enable)
  ```

  <a id="worked-capi_2322d43fc14d4e73"></a>
  **LMX example · `ic_enable_hint`**

  Record the answer from `ic_enable_hint` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_hint(enable)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [isocline.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-246)

  Source: [isocline.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-369) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-372) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2322d43fc14d4e73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:372 (isocline: ic_enable_hint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-372) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L11922)

  Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

  **Result:** the previous setting.

  **Call shape [`ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L11922):**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(input_enable)
  ```

  **C implementation:** [isocline.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-274)

  Source: [isocline.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-364) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-367) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_dfc58e9acc2bffe6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:367 (isocline: ic_enable_inline_help)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-367) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L11928)

  Disable or enable multi-line input (enabled by default). Returns the previous setting.

  **Call shape [`ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L11928):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(input_enable)
  ```

  **C implementation:** [isocline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-183)

  Source: [isocline.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-333) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-335) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_422d348f9b1d291d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:335 (isocline: ic_enable_multiline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-335) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L11935)

  Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

  **Call shape [`ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L11935):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
  ```

  **C implementation:** [isocline.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-239)

  Source: [isocline.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-359) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856) · [isocline.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-362) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_98333dcc06c73619).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:362 (isocline: ic_enable_multiline_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-362) · [LMX adapter: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11856)

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11647)

  Set the default completion handler.

  **Call shape [`ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11647):**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
  ```

  **C implementation:** [completions.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-291)

  Source: [isocline.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-167) · [LMX adapter: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11639) · [isocline.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-172) · [LMX adapter: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11639)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3393fa33dc42a126).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:172 (isocline: ic_set_default_completer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-172) · [LMX adapter: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11639)

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L11851)

  Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

  **Call shape [`ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L11851):**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
  ```

  **C implementation:** [isocline.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-327)

  Source: [isocline.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-279) · [LMX adapter: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11844) · [isocline.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-281) · [LMX adapter: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11844)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8d62eb5031ab95ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:281 (isocline: ic_set_default_highlighter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-281) · [LMX adapter: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11844)

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11185)

  Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

  **Call shape [`ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11185):**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
  ```

  **C implementation:** [isocline.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-307)

  Source: [isocline.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-398) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180) · [isocline.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-400) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a50a297a2d4013fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:400 (isocline: ic_set_insertion_braces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-400) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180)

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11191)

  Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

  **Call shape [`ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11191):**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
  ```

  **C implementation:** [isocline.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-288)

  Source: [isocline.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-391) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180) · [isocline.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-393) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80a212c5dc28c113).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:393 (isocline: ic_set_matching_braces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-393) · [LMX adapter: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11180)

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11219)

  **Call shape [`ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11219):**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
  ```

  **C implementation:** [isocline.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-178)

  Source: [isocline.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-325) · [LMX adapter: ui.lm2:11213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11213)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8d999215646486a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:325 (isocline: ic_set_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-325) · [LMX adapter: ui.lm2:11213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11213)

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11415)

  Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

  **Call shape [`ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11415):**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
  ```

  **C implementation:** [isocline.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-260)

  Source: [isocline.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-383) · [LMX adapter: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11406) · [isocline.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-386) · [LMX adapter: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11406)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6c5fcf7acf42bfcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:386 (isocline: ic_set_tty_esc_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-386) · [LMX adapter: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11406)

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12978)

  **Upstream usage excerpt:**

  ```c
  }

  /* Size matters not for the parser */
  VTerm *vt = vterm_new(25, 80);
  vterm_set_utf8(vt, 1);
  vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
  vterm_parser_set_emit_nul(vt, true);

  int len;
  char buffer[1024];
  while((len = read(fd, buffer, sizeof(buffer))) > 0) {
    vterm_input_write(vt, buffer, len);
  }
  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12978):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
  ```

  **C implementation:** [parser.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-388)

  Source: [vterm.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-415) · [LMX adapter: ui.lm2:12969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12969) · [vterm-dump.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_73924eec648e5832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L12936)

  Normally NUL, CAN, SUB and DEL are ignored. Setting this true causes them to be emitted by the 'control' callback

  **Upstream usage excerpt:**

  ```c

  /* Size matters not for the parser */
  VTerm *vt = vterm_new(25, 80);
  vterm_set_utf8(vt, 1);
  vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
  vterm_parser_set_emit_nul(vt, true);

  int len;
  char buffer[1024];
  while((len = read(fd, buffer, sizeof(buffer))) > 0) {
    vterm_input_write(vt, buffer, len);
  }

  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L12936):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
  ```

  **C implementation:** [parser.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-399)

  Source: [vterm.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-418) · [LMX adapter: ui.lm2:12928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12928) · [vterm.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-421) · [LMX adapter: ui.lm2:12928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12928)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4452c67a1ff86acb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12659)

  Back-compat alias for the brief time it was in 0.3-RC1

  **Call shape [`vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12659):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
  ```

  **C implementation:** [screen.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1043)

  Source: [vterm.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-556) · [LMX adapter: ui.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12652) · [vterm.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-559) · [LMX adapter: ui.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12652)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_05c683806eaffc60).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12680)

  **Call shape [`vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12680):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
  ```

  **C implementation:** [screen.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1032)

  Source: [vterm.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-554) · [LMX adapter: ui.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12674)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ed1341e7a5f773e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12708)

  **Call shape [`vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12708):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
  ```

  **C implementation:** [screen.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1053)

  Source: [vterm.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-548) · [LMX adapter: ui.lm2:12699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12699)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f0098d09cae5d12a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12647)

  **Call shape [`vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12647):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
  ```

  **C implementation:** [screen.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1091)

  Source: [vterm.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-571) · [LMX adapter: ui.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12641)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_aee53d16e0045d42).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12722)

  **Call shape [`vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12722):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
  ```

  **C implementation:** [screen.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1064)

  Source: [vterm.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-551) · [LMX adapter: ui.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12713)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_886cfa9f8a24aec6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12761)

  **Call shape [`vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12761):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
  ```

  **C implementation:** [pen.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-271)

  Source: [vterm.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-471) · [LMX adapter: ui.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12755)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_11e3f68f71657fea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12828)

  **Call shape [`vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12828):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
  ```

  **C implementation:** [state.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2144)

  Source: [vterm.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-459) · [LMX adapter: ui.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12819)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_63fc385ca2cbf368).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12814)

  **Call shape [`vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12814):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
  ```

  **C implementation:** [state.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2256)

  Source: [vterm.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-490) · [LMX adapter: ui.lm2:12802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12802)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_da1727c93f89e1a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12737)

  **Call shape [`vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12737):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
  ```

  **C implementation:** [state.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2181)

  Source: [vterm.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-473) · [LMX adapter: ui.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12727)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c3ccc8ff2f4f1e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12842)

  **Call shape [`vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12842):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
  ```

  **C implementation:** [state.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2164)

  Source: [vterm.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-462) · [LMX adapter: ui.lm2:12833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12833)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ea995af0b7f35903).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

P is isocline-allocated memory for ic_free. Vt is the terminal to release with vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12054)

  Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

  **Call shape [`ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12054):**

  ```lm2
  ui\terminal\isocline\ic_free(input_p)
  ```

  <a id="worked-capi_687bed36b02f2175"></a>
  **LMX example · `ic_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ui\terminal\isocline\ic_free(p)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ic_free`.

  **C implementation:** [isocline.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-334)

  Source: [isocline.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-612) · [LMX adapter: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12049) · [isocline.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-613) · [LMX adapter: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12049)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687bed36b02f2175).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:613 (isocline: ic_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-613) · [LMX adapter: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12049)

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13209)

  **Upstream usage excerpt:**

  ```c
    }

    printf("\n");

    close(fd);
    vterm_free(vt);

    return 0;
  }
  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13209):**

  ```lm2
  ui\terminal\libvterm\vterm_free(input_vt)
  ```

  **C implementation:** [vterm.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-84)

  Source: [vterm.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-345) · [LMX adapter: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13205) · [vterm-dump.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=en#line-242)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_07121186a227ba91).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `cenv` | The completion environment; Has_completions reports whether candidates were added. |
| `major`, `minor` | The libvterm header version to check against the linked library. |
| `prop` | The VTerm property ID whose value type is queried. |
| `vt`, `screen`, `state` | The object whose size, callback data or line information is queried. |
| `rowsp`, `colsp`, `rows`, `cols` | Get_size writes row/column counts through rowsp/colsp; set_size takes new rows/cols values. |
| `pos`, `row` | The cell position for is_eol or row index for get_lineinfo. |

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11972)

  Get the current continuation prompt marker.

  **Call shape [`ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11972):**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  **C implementation:** [isocline.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-173)

  Source: [isocline.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-330) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966) · [isocline.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-331) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f0f01bf97f0d71a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:331 (isocline: ic_get_continuation_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-331) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966)

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11978)

  Get the current prompt marker.

  **Call shape [`ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11978):**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  **C implementation:** [isocline.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-168)

  Source: [isocline.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-327) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966) · [isocline.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-328) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2b0d81eabe873216).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:328 (isocline: ic_get_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-328) · [LMX adapter: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11966)

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12066)

  Do we have already some completions?

  **Call shape [`ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12066):**

  ```lm2
  ui\terminal\isocline\ic_has_completions(input_cenv)
  ```

  <a id="worked-capi_997c2493e3e5d4c7"></a>
  **LMX example · `ic_has_completions`**

  Record the answer from `ic_has_completions` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_has_completions(cenv)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [completions.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-161)

  Source: [isocline.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-420) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059) · [isocline.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-421) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_997c2493e3e5d4c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:421 (isocline: ic_has_completions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-421) · [LMX adapter: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12059)

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12515)

  **Call shape [`vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12515):**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(input_major input_minor)
  ```

  **C implementation:** [vterm.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-415)

  Source: [vterm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-323) · [LMX adapter: ui.lm2:12509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12509)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f67aa59dbb9b9df8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12384)

  **Call shape [`vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12384):**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(input_prop)
  ```

  **C implementation:** [vterm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-287)

  Source: [vterm.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-619) · [LMX adapter: ui.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12378)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_30fadd04f31dc713).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13173)

  **Call shape [`vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13173):**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
  ```

  **C implementation:** [vterm.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-108)

  Source: [vterm.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-347) · [LMX adapter: ui.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13165)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_04ecb73768a778a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13183)

  **Call shape [`vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13183):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
  ```

  **C implementation:** [parser.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-394)

  Source: [vterm.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-416) · [LMX adapter: ui.lm2:13178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13178)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b56507befabaa18b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13229)

  **Call shape [`vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13229):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
  ```

  **C implementation:** [screen.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1059)

  Source: [vterm.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-549) · [LMX adapter: ui.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13224)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c0e2b2ac90c6fc92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13234)

  **Call shape [`vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13234):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
  ```

  **C implementation:** [screen.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1069)

  Source: [vterm.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-552) · [LMX adapter: ui.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13224)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_cd6e95f0fd7d1944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13003)

  **Call shape [`vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13003):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
  ```

  **C implementation:** [screen.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1009)

  Source: [vterm.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-600) · [LMX adapter: ui.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12996)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1efba1fdf20de5cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L12893)

  **Call shape [`vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L12893):**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
  ```

  **C implementation:** [vterm.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-116)

  Source: [vterm.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-348) · [LMX adapter: ui.lm2:12885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12885)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b7a6ef968218c237).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13252)

  **Call shape [`vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13252):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
  ```

  **C implementation:** [state.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2159)

  Source: [vterm.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-460) · [LMX adapter: ui.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13247)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c137b70e854df2ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13107)

  **Call shape [`vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13107):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
  ```

  **C implementation:** [state.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2251)

  Source: [vterm.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-476) · [LMX adapter: ui.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13099)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fb542d4f37658ab1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13257)

  **Call shape [`vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13257):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
  ```

  **C implementation:** [state.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2176)

  Source: [vterm.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-463) · [LMX adapter: ui.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13247)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c4a6ca7ba3adeca6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `_malloc`, `_realloc`, `_free` | The custom isocline allocator functions. |
| `sz` | The requested allocation size in bytes. |
| `rows`, `cols`, `funcs`, `allocdata` | The new terminal’s row/column dimensions; funcs and allocdata supply its custom allocator. |
| `screen`, `hard`, `state` | The object to reset; nonzero hard selects a full reset, while zero selects a soft reset. |

Ic_term_init/reset take no arguments and initialize/reset terminal presentation.

- [`ui\terminal\ic_init_custom_alloc`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced)

  Initialize with custom allocation functions. This must be called as the first function in a program!

  **Call form `ic_init_custom_alloc`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [isocline.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-608) · [LMX description: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90) · [isocline.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-610) · [LMX description: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:610 (isocline: ic_init_custom_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-610) · [LMX description: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90)

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12095)

  Allocate using the current memory allocator.

  **Call shape [`ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12095):**

  ```lm2
  ui\terminal\isocline\ic_malloc(input_sz)
  ```

  <a id="worked-capi_5e2f6139bac65a1b"></a>
  **LMX example · `ic_malloc`**

  Save the address returned by `ic_malloc` and check it before accessing the data.

  ```lm2
  @: address := ui\terminal\isocline\ic_malloc(sz)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [isocline.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-339)

  Source: [isocline.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-615) · [LMX adapter: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12089) · [isocline.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-616) · [LMX adapter: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12089)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5e2f6139bac65a1b).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:616 (isocline: ic_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-616) · [LMX adapter: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12089)

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12038)

  ------------------------------------------------------------- Terminal -------------------------------------------------------------

  **Call shape [`ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12038):**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  **C implementation:** [isocline.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-359)

  Source: [isocline.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-355) · [isocline.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-522) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3957c08faa95c2f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:522 (isocline: ic_term_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-522) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12044)

  Reset the text attributes.

  **Call shape [`ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12044):**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  **C implementation:** [isocline.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-402)

  Source: [isocline.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-568) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001) · [isocline.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-569) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fd31b148a34a0d13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:569 (isocline: ic_term_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-569) · [LMX adapter: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12001)

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12527)

  A convenient shortcut for default cases

  **Upstream usage excerpt:**

  ```c
    special_begin = "\x1b[7m{";
    special_end   = "}\x1b[m";
  }

  /* Size matters not for the parser */
  VTerm *vt = vterm_new(25, 80);
  vterm_set_utf8(vt, 1);
  vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
  vterm_parser_set_emit_nul(vt, true);

  int len;
  char buffer[1024];
  while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  ```

  Read text with escape sequences from a file or standard input. Example license — MIT.

  **Call shape [`vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12527):**

  ```lm2
  ui\terminal\libvterm\vterm_new(input_rows input_cols)
  ```

  **C implementation:** [vterm.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-30)

  Source: [vterm.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-340) · [LMX adapter: ui.lm2:12519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12519) · [vterm.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-341) · [LMX adapter: ui.lm2:12519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12519)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_89640449f9e1bbb3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

  <a id="scenario-more_systems_terminal_cursor"></a>
  **Apply carriage return to a terminal screen**

  Feed a virtual terminal “abc”, a carriage return and “X”. A carriage return moves the cursor to the start of the current row.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTerminalCursor:
      return: int
      run:
          @ui\terminal\libvterm\VTerm: terminal := ui\terminal\libvterm\vterm_new(2 8)
          Standard\assert(terminal != 0)
          @ui\terminal\libvterm\VTermScreen: screen := ui\terminal\libvterm\vterm_obtain_screen(terminal)
          ui\terminal\libvterm\vterm_screen_reset(screen 1)
          Standard\assert(ui\terminal\libvterm\vterm_input_write(terminal "abc\rX" 5) = 5)
          ui\terminal\libvterm\VTermRect: area
          area\start_row := 0
          area\end_row := 1
          area\start_col := 0
          area\end_col := 3
          [8]char: text
          Standard\memset(@text[0] 0 8)
          Standard\assert(ui\terminal\libvterm\vterm_screen_get_text(screen @text[0] 8 area) = 3)
          Standard\assert(Standard\memcmp(@text[0] "Xbc" 3) = 0)
          ui\terminal\libvterm\VTermPos: cursor
          ui\terminal\libvterm\vterm_state_get_cursorpos(ui\terminal\libvterm\vterm_obtain_state(terminal) @cursor)
          Standard\assert(cursor\row = 0 && cursor\col = 1)
          ui\terminal\libvterm\vterm_free(terminal)
          Standard\puts("terminal text = Xbc; cursor = (0, 1)")
          return: 0
  ```

  The screen contains “Xbc” and the cursor is at column 1. The screen lives in memory and requires no terminal window.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_terminal_cursor.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_terminal_cursor.lm3&lang=en&ref=main#line-1)

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12594)

  This shortcuts are generally discouraged in favour of just using vterm_build()

  **Call shape [`vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12594):**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
  ```

  **C implementation:** [vterm.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-38)

  Source: [vterm.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-342) · [LMX adapter: ui.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12582) · [vterm.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-343) · [LMX adapter: ui.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12582)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_492ac9a7dec72247).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12669)

  **Call shape [`vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12669):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
  ```

  **C implementation:** [screen.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-902)

  Source: [vterm.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-573) · [LMX adapter: ui.lm2:12663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12663)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_5ce61d39f0b6a75b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12771)

  **Call shape [`vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12771):**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
  ```

  **C implementation:** [state.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2072)

  Source: [vterm.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-465) · [LMX adapter: ui.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12765)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_19941ef2b7805c22).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

[All operator groups](../operators.en.md)
