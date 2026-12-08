# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\terminal`.

A terminal combines a byte stream, screen cells and keyboard events. A line editor adds history and completion; a terminal emulator parses input and reports screen changes through callbacks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libvterm | [Help](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L12373) | A virtual-terminal parser consumes byte sequences without requiring a real terminal window. |
| Isocline | [Help](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L11334) | Interactive line editing exposes small character predicates for completion and syntax classification. |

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

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11827)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11827):**

  ```lm2
  ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-274)

  Source: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_21b85d747195a51c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11867)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11867):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-278)

  Source: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_786036d83e0e4089).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11891)

  Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape [`ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11891):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-282)

  Source: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9e8bb2abb1549007).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion_prim](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11908)

  In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

  **Call shape [`ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11908):**

  ```lm2
  ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-265)

  Source: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_74fe044a4c08fee3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11848)

  Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

  **Call shape [`ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11848):**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completers.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-673)

  Source: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5905a580de9b7c96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_filename](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11949)

  Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

  **Call shape [`ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11949):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completers.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-126)

  Source: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c5092158630d737).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_qword](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11931)

  Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

  **Call shape [`ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11931):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_348e806bef8cd59e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_qword_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11961)

  Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

  **Call shape [`ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11961):**

  ```lm2
  ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-40)

  Source: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1d78493910db1d65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_word](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12235)

  Get the completion argument passed to `ic_set_completer`.

  **Call shape [`ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12235):**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-157)

  Source: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_629408f068cd8c4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_completion_arg](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Call form `ic_completion_input`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_completion_input](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11357)

  Add an entry to the history

  **Call shape [`ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11357):**

  ```lm2
  ui\terminal\isocline\ic_history_add(input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-215)

  Source: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_500d39e44a73e125).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_add](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12160)

  Clear the history.

  **Call shape [`ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12160):**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-220)

  Source: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_abff5f08250e384c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_clear](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12167)

  Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

  **Call shape [`ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12167):**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-210)

  Source: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7421b425a9a54bdf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_remove_last](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11735)

  Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

  **Call shape [`ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11735):**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1045)

  Source: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6ec3857fc0d04bd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_match_any_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11392)

  Read input from the user using rich editing abilities.

  **Result:** the heap allocated input on succes, which should be `free`d by the caller.
  Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

  If the standard input (`stdin`) has no editing capability
  (like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
  the input is read directly from the input stream up to the
  next line without editing capability.
  See also `ic_set_prompt_marker`(), `ic_style_def`()

  **Call shape [`ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11392):**

  ```lm2
  ui\terminal\isocline\ic_readline(input_prompt_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-58)

  Source: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_209ce23533dedb8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_readline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11755)

  ------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

  **Call shape [`ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11755):**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-459)

  Source: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3452f8f3be11817e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_readline_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Permits duplicate history entries. |
| `fname`, `max_entries` | The history file and entry limit; fname = NULL disables disk persistence, while max_entries = -1 selects the default limit. |
| `delay_ms` | The delay before showing a hint, in milliseconds. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L12068)

  Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

  **Call shape [`ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L12068):**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-200)

  Source: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a2e86ada4ec39d1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_history_duplicates](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11569)

  Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

  **Call shape [`ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11569):**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-253)

  Source: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_92c9323cfd89adde).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_hint_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11592)

  **Call shape [`ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11592):**

  ```lm2
  ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-205)

  Source: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_614d49baf463b821).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_history](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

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

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L12042)

  Disable or enable color output (enabled by default). Returns the previous setting.

  **Call shape [`ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L12042):**

  ```lm2
  ui\terminal\isocline\ic_enable_color(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-195)

  Source: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_24d07236d0cdd56d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_color](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12901)

  Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

  **Call shape [`vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12901):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1172)

  Source: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2cffd7d8c381b9e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13001)

  **Call shape [`vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13001):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-242)

  Source: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_6d26dc0bcdfb03b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12988)

  **Call shape [`vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12988):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-257)

  Source: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_487c619a32b5f535).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Closes the style region opened by ic_style_open and restores the preceding style.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12173)

  End a global style.

  **Call shape [`ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12173):**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-143)

  Source: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_38e0ba10921e93bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_close](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def binds a name to a style description; style_open applies a description to an output region, and term_style to subsequent terminal output. |
| `foreground`, `color` | Foreground selects text or background; color is an ANSI index or 0xRRGGBB value in the matching function. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb writes VTermColor to col from idx or input RGB components from 0 to 255. |
| `screen`, `state` | Convert_color_to_rgb uses this screen/state palette and replaces col with its RGB value. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11459)

  Define or redefine a style.

  **Call shape [`ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11459):**

  ```lm2
  ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-133)

  Source: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f3f2441b053e3a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_def](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11366)

  Start a global style that is only reset when calling a matching ic_style_close().

  **Call shape [`ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11366):**

  ```lm2
  ui\terminal\isocline\ic_style_open(input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-138)

  Source: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b111cd99f579832a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_open](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11787)

  Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

  **Call shape [`ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11787):**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-440)

  Source: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3006fe08e240fc02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_color_ansi](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11800)

  Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

  **Call shape [`ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11800):**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-447)

  Source: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e466eb5c034acf7b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_color_rgb](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11468)

  Set text attributes from a style.

  **Call shape [`ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11468):**

  ```lm2
  ui\terminal\isocline\ic_term_style(input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-408)

  Source: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9f547aee30db0611).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_style](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12813)

  Construct a new VTermColor instance representing an indexed color with the given index.

  **Call shape [`vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12813):**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-199)

  Source: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_be609c042b02976e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12829)

  Constructs a new VTermColor instance representing the given RGB values.

  **Call shape [`vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12829):**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-186)

  Source: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_83ea1f683507bbe2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13231)

  Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

  **Call shape [`vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13231):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1155)

  Source: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_045d2378cdbcc563).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13332)

  Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

  **Call shape [`vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13332):**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-263)

  Source: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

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

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L12142)

  Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

  **Call shape [`ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L12142):**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-414)

  Source: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fbf6ed1ab4f53088).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_get_color_bits](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13510)

  Compares two colours. Returns true if the colors are equal, false otherwise.

  **Call shape [`vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13510):**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-211)

  Source: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_227a9c57f3389ea0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12421)

  **Call shape [`vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12421):**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-266)

  Source: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f01f95274566fd96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13247)

  **Call shape [`vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13247):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1127)

  Source: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_683b0a4f8e541da8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13345)

  **Call shape [`vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13345):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-231)

  Source: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e04f86b8912a23e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13319)

  **Call shape [`vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13319):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-237)

  Source: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bf437423a05bbe50).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13294)

  **Call shape [`vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13294):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-551)

  Source: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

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

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11604)

  Convenience: character class for digits (`[0-9]`).

  **Call shape [`ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11604):**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-977)

  Source: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_431c8368cb0a34c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_digit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11611)

  Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Call shape [`ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11611):**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1005)

  Source: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4f68658d91d0157b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_filename_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11618)

  Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

  **Call shape [`ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11618):**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-984)

  Source: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_383867abf4cdf41d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_hexdigit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11625)

  Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

  **Call shape [`ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11625):**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-998)

  Source: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_10c607ac1a8c31d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_idletter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11632)

  Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

  **Call shape [`ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11632):**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-991)

  Source: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b92b4ce8654985ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11639)

  Convenience: character class for non-separators.

  **Call shape [`ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11639):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-971)

  Source: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e821a131fb52d595).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_nonseparator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11646)

  Convenience: character class for non-whitespace `[^ \t\r\n]`.

  **Call shape [`ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11646):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-959)

  Source: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_179df7be17a1b099).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_nonwhite](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11654)

  Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

  **Call shape [`ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11654):**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-964)

  Source: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d86adefe37be8572).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_separator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11661)

  Convenience: character class for whitespace `[ \t\r\n]`.

  **Call shape [`ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11661):**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-952)

  Source: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8ef1e0e6a226db6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_white](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11697)

  Convenience: If this is a token start, return the length. Otherwise return 0.

  **Call shape [`ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11697):**

  ```lm2
  ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1012)

  Source: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_bfb5c7eccd0dffdb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_is_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13476)

  **Call shape [`vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13476):**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-128)

  Source: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a997d3a3397f5c92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13280)

  Neither of these functions NUL-terminate the buffer

  **Call shape [`vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13280):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-960)

  Source: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7fa46852b5b4ab83).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13263)

  **Call shape [`vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13263):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-965)

  Source: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b3d6ef158424b050).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_431c8368cb0a34c1"></a>
#### Call template: `ui\terminal\ic_char_is_digit`

Classify the one-byte character 7 as an ASCII digit.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: s
        long: len
        return: native_bool
        run:
            return: ui\terminal\ic_char_is_digit(s len)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `s` | A readable one-byte character span beginning with ASCII 7. |
| `len` | `1` — Byte length of the character span. |

Conditions of this example:

- The predicate expects exactly one byte for its ASCII digit class; it is not a general Unicode numeric-category query.
- The input is borrowed only for this call. No terminal initialization or line-read operation is needed.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L53) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L67)

Test execution status: `NOT_RUN`.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `pos` | Input UTF-8 text and a byte position. Next/prev_char returns the next/previous code point’s byte position. |
| `is_token_char`, `token` | Match_token checks token equality using boundaries defined by is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar sends entered code point c to the terminal with modifier mask mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11716)

  Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

  **Call shape [`ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11716):**

  ```lm2
  ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1030)

  Source: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d6fdec3a5dc59fb4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_match_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11674)

  Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

  **Call shape [`ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11674):**

  ```lm2
  ui\terminal\isocline\ic_next_char(input_s input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-926)

  Source: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9281e5076b28b044).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_next_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11682)

  ------------------------------------------------------------- String helpers -------------------------------------------------------------

  **Call shape [`ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11682):**

  ```lm2
  ui\terminal\isocline\ic_prev_char(input_s input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stringbuf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-918)

  Source: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7bf81d9788fd6f6e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_prev_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L13192)

  **Call shape [`vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L13192):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keyboard.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-7)

  Source: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8ba2589fb922ce4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Vt selects the terminal; is_utf8 enables or disables UTF-8 parsing of incoming text.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13082)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13082):**

  ```lm2
  ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-133)

  Source: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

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

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11429)

  **Call shape [`ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11429):**

  ```lm2
  ui\terminal\isocline\ic_print(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-123)

  Source: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9da3a00da448844b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_print](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Print formatted with bbcode markup.

  **Call form `ic_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [isocline.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-111)

  Source: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_printf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11435)

  Print with bbcode markup ending with a newline.

  **Call shape [`ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11435):**

  ```lm2
  ui\terminal\isocline\ic_println(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-128)

  Source: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8622c71372dcb45a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_println](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12185)

  Flush the terminal output. (happens automatically on newline characters ('\n') as well).

  **Call shape [`ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12185):**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-371)

  Source: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a173d8b3151bc214).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_flush](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11767)

  Write a formatted string to the console.

  **Call shape [`ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11767):**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-396)

  Source: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_642ef950c2bf7970).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_vwritef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11441)

  Write a string to the console (and process CSI escape sequences).

  **Call shape [`ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11441):**

  ```lm2
  ui\terminal\isocline\ic_term_write(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-377)

  Source: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4b36eaa0e0460bc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_write](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Write a formatted string to the console. (and process CSI escape sequences)

  **Call form `ic_term_writef`:** variadic arguments require a finite typed specialization

  **C implementation:** [isocline.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-389)

  Source: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_writef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11447)

  Write a string to the console and end with a newline (and process CSI escape sequences).

  **Call shape [`ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11447):**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-383)

  Source: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1e4f6762a2e26e9d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_writeln](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11774)

  Print formatted with bbcode markup.

  **Call shape [`ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11774):**

  ```lm2
  ui\terminal\isocline\ic_vprintf(input_fmt input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-118)

  Source: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_204c76298c197590).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_vprintf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12765)

  **Call shape [`vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12765):**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-374)

  Source: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_019a709477c59251).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L13071)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L13071):**

  ```lm2
  ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-111)

  Source: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1c04d5e5b12cc7e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L13166)

  This too

  **Call shape [`vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L13166):**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-251)

  Source: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2f4df65fd6cac47e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13438)

  **Call shape [`vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13438):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1074)

  Source: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fd754292cb5c7dd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Call template: `ui\terminal\vterm_input_write`

Feed the three ASCII bytes ABC to a new 2-by-4 virtual terminal and check that all three bytes were consumed.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ui\terminal\libvterm\VTerm: vt
        const_char_ptr: bytes
        size_t: len
        return: size_t
        run:
            return: ui\terminal\vterm_input_write(vt bytes len)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `vt` | A valid VTerm created with two rows and four columns, with its state obtained and hard-reset so the cursor begins at row zero, column zero. |
| `bytes` | A readable buffer containing the bytes A, B, C. |
| `len` | `3` — Input byte count. |

Conditions of this example:

- Any installed parser/state callbacks complete synchronously and consume their supplied text; this fixture can use the library's normal state layer.
- The fixture owns the VTerm and frees it with vterm_free. The input buffer is borrowed only during the call.

The check expects the native result: `3`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| The state-layer cursor remains on the first row. | `0` |
| The state-layer cursor advances once per printable ASCII character; this also verifies parsing effects. | `3` |

[LMX example](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L63) · [LMX test](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L90)

Test execution status: `NOT_RUN`.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output-buffer used, free or total byte capacity is queried. |
| `screen`, `pos`, `cell` | Get_cell reads screen cell pos and writes its description to cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13485)

  **Call shape [`vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13485):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-241)

  Source: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bc77f92f848ea8a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13490)

  **Call shape [`vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13490):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-246)

  Source: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1e940cdd92a9508d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13497)

  These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

  **Call shape [`vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13497):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-236)

  Source: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4189fea112c1b213).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13219)

  Copy internal to external representation of a screen cell

  **Call shape [`vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13219):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-971)

  Source: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_785d273718067876).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output bytes are delivered to the handler. |
| `func`, `user` | The callback receives output bytes, their length and user instead of buffering those bytes for output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L13151)

  **Call shape [`vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L13151):**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-138)

  Source: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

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

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13410)

  **Call shape [`vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13410):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keyboard.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-222)

  Source: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_90536870260477b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L13057)

  **Call shape [`vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L13057):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keyboard.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-128)

  Source: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f505fd0f1bb22226).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13415)

  **Call shape [`vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13415):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keyboard.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-216)

  Source: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7aa2b2b1cb10b997).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L13125)

  **Call shape [`vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L13125):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mouse.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-73)

  Source: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_efd529beb786bf8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L13110)

  **Call shape [`vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L13110):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mouse.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-54)

  Source: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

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

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12843)

  move a rect

  **Call shape [`vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12843):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-58)

  Source: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_458aa5ed4a42d0b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12784)

  **Call shape [`vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12784):**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-305)

  Source: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fccd963344d5302c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13356)

  **Call shape [`vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13356):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2139)

  Source: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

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

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L12152)

  ------------------------------------------------------------- Interface -------------------------------------------------------------

  **Call shape [`ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L12152):**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-153)

  Source: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_f93fe91368a8df4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_async_stop](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11993)

  Set the style of characters starting at position `pos`.

  **Call shape [`ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11993):**

  ```lm2
  ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [highlight.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-106)

  Source: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9741ce80f92e34e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11977)

  Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

  **Call shape [`ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11977):**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [highlight.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-111)

  Source: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d7f50b7bf1ecd77c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_highlight_formatted](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11414)

  Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

  **Call shape [`ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11414):**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [common.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-103)

  Source: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_641e05dcd89c8be1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_istarts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11421)

  Convenience: does a string `s` starts with a given `prefix` ?

  **Call shape [`ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11421):**

  ```lm2
  ui\terminal\isocline\ic_starts_with(input_s input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-80)

  Source: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687d1351069a49c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_starts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12225)

  Do we already have enough completions and should we return if possible? (for improved latency)

  **Call shape [`ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12225):**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-165)

  Source: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c9430ea973b3a65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_stop_completing](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  Duplicate a string using the current memory allocator.

  **Call shape [`ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11402):**

  ```lm2
  ui\terminal\isocline\ic_strdup(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-344)

  Source: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_cbe84f70431e3246).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_strdup](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L12098)

  Set text attribute to bold.

  **Call shape [`ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L12098):**

  ```lm2
  ui\terminal\isocline\ic_term_bold(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-420)

  Source: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_28cc46224cff211a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_bold](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12179)

  Call this when done with the terminal functions.

  **Call shape [`ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12179):**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-365)

  Source: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e446d263db9c2f4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_done](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L12104)

  Set text attribute to italic.

  **Call shape [`ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L12104):**

  ```lm2
  ui\terminal\isocline\ic_term_italic(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-430)

  Source: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_29f3f8112c79c04e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_italic](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L12110)

  Set text attribute to reverse video.

  **Call shape [`ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L12110):**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-435)

  Source: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e1e6569a5de43718).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_reverse](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L12116)

  Set text attribute to underline.

  **Call shape [`ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L12116):**

  ```lm2
  ui\terminal\isocline\ic_term_underline(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-425)

  Source: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_726446a333202550).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_underline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13521)

  A handy macro for defaulting values out of builder fields

  **Call shape [`vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13521):**

  ```lm2
  ui\terminal\libvterm\vterm_build(input_builder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-51)

  Source: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f1bdb717b32b3dfe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13388)

  **Call shape [`vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13388):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1021)

  Source: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1a9f4034070d4c76).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13397)

  **Call shape [`vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13397):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2059)

  Source: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_d1da4cd62d5f5846).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12494)

  order points by on-screen flow order

  **Call shape [`vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12494):**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-38)

  Source: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_e5cf20a7d347d0f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12750)

  true if the rect contains the point

  **Call shape [`vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12750):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-51)

  Source: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_eaa1e66a9ccf2476).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13461)

  **Call shape [`vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13461):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2239)

  Source: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_faf312a9966e23c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13466)

  **Call shape [`vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13466):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2245)

  Source: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a14240399b2d9956).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12954)

  **Call shape [`vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12954):**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2268)

  Source: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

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

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L12017)

  Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

  **Call shape [`ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L12017):**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-225)

  Source: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8b28f10be45f8b3b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_auto_tab](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L12024)

  Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

  **Call shape [`ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L12024):**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-190)

  Source: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80c8c2b51174a179).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_beep](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L12030)

  Enable automatic brace insertion (enabled by default).

  **Call shape [`ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L12030):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-300)

  Source: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e8b4777b3c3a90ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_brace_insertion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L12036)

  Enable highlighting of matching braces (and error highlight unmatched braces).`

  **Call shape [`ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L12036):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-281)

  Source: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_15dd6f79bd8d6688).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_brace_matching](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L12048)

  Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

  **Call shape [`ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L12048):**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-232)

  Source: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_622cbac067f022e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_completion_preview](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L12055)

  Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

  **Call shape [`ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L12055):**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-267)

  Source: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2a95c471382a3a05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L12062)

  Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

  **Result:** the previous setting.

  **Call shape [`ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L12062):**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-246)

  Source: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2322d43fc14d4e73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_hint](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L12076)

  Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

  **Result:** the previous setting.

  **Call shape [`ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L12076):**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-274)

  Source: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_dfc58e9acc2bffe6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_inline_help](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L12082)

  Disable or enable multi-line input (enabled by default). Returns the previous setting.

  **Call shape [`ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L12082):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-183)

  Source: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_422d348f9b1d291d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_multiline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L12089)

  Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

  **Call shape [`ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L12089):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-239)

  Source: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_98333dcc06c73619).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_multiline_indent](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11813)

  Set the default completion handler.

  **Call shape [`ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11813):**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-291)

  Source: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3393fa33dc42a126).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_default_completer](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L12005)

  Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

  **Call shape [`ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L12005):**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-327)

  Source: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8d62eb5031ab95ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_default_highlighter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11342)

  Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

  **Call shape [`ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11342):**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-307)

  Source: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a50a297a2d4013fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_insertion_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11348)

  Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

  **Call shape [`ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11348):**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-288)

  Source: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80a212c5dc28c113).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_matching_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11376)

  **Call shape [`ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11376):**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-178)

  Source: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8d999215646486a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11581)

  Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

  **Call shape [`ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11581):**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-260)

  Source: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6c5fcf7acf42bfcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_tty_esc_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13179)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13179):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-388)

  Source: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_73924eec648e5832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L13138)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L13138):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-399)

  Source: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4452c67a1ff86acb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12866)

  Back-compat alias for the brief time it was in 0.3-RC1

  **Call shape [`vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12866):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1043)

  Source: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_05c683806eaffc60).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12887)

  **Call shape [`vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12887):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1032)

  Source: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ed1341e7a5f773e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12914)

  **Call shape [`vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12914):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1053)

  Source: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f0098d09cae5d12a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12854)

  **Call shape [`vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12854):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1091)

  Source: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_aee53d16e0045d42).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12927)

  **Call shape [`vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12927):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1064)

  Source: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_886cfa9f8a24aec6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12965)

  **Call shape [`vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12965):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pen.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-271)

  Source: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_11e3f68f71657fea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13031)

  **Call shape [`vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13031):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2144)

  Source: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_63fc385ca2cbf368).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13018)

  **Call shape [`vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13018):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2256)

  Source: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_da1727c93f89e1a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12941)

  **Call shape [`vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12941):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2181)

  Source: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c3ccc8ff2f4f1e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L13044)

  **Call shape [`vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L13044):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2164)

  Source: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ea995af0b7f35903).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

P is isocline-allocated memory for ic_free. Vt is the terminal to release with vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12208)

  Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

  **Call shape [`ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12208):**

  ```lm2
  ui\terminal\isocline\ic_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-334)

  Source: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687bed36b02f2175).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_free](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13405)

  **Upstream usage excerpt:**

  ```c
    }

    printf("\n");

    close(fd);
    vterm_free(vt);

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13405):**

  ```lm2
  ui\terminal\libvterm\vterm_free(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-84)

  Source: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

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

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12126)

  Get the current continuation prompt marker.

  **Call shape [`ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12126):**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-173)

  Source: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f0f01bf97f0d71a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_get_continuation_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12132)

  Get the current prompt marker.

  **Call shape [`ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12132):**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-168)

  Source: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2b0d81eabe873216).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_get_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12219)

  Do we have already some completions?

  **Call shape [`ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12219):**

  ```lm2
  ui\terminal\isocline\ic_has_completions(input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [completions.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-161)

  Source: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_997c2493e3e5d4c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_has_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12725)

  **Call shape [`vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12725):**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(input_major input_minor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-415)

  Source: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f67aa59dbb9b9df8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12514)

  **Call shape [`vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12514):**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-287)

  Source: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_30fadd04f31dc713).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13369)

  **Call shape [`vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13369):**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-108)

  Source: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_04ecb73768a778a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13379)

  **Call shape [`vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13379):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-394)

  Source: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b56507befabaa18b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13425)

  **Call shape [`vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13425):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1059)

  Source: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c0e2b2ac90c6fc92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13430)

  **Call shape [`vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13430):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1069)

  Source: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_cd6e95f0fd7d1944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13204)

  **Call shape [`vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13204):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1009)

  Source: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1efba1fdf20de5cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L13095)

  **Call shape [`vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L13095):**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-116)

  Source: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b7a6ef968218c237).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13448)

  **Call shape [`vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13448):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2159)

  Source: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c137b70e854df2ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13306)

  **Call shape [`vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13306):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2251)

  Source: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fb542d4f37658ab1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13453)

  **Call shape [`vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13453):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2176)

  Source: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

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

  Source: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_init_custom_alloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12246)

  Allocate using the current memory allocator.

  **Call shape [`ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12246):**

  ```lm2
  ui\terminal\isocline\ic_malloc(input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [isocline.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-339)

  Source: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5e2f6139bac65a1b).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_malloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12192)

  ------------------------------------------------------------- Terminal -------------------------------------------------------------

  **Call shape [`ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12192):**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-359)

  Source: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3957c08faa95c2f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_init](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12198)

  Reset the text attributes.

  **Call shape [`ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12198):**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [isocline.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-402)

  Source: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fd31b148a34a0d13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_reset](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12737)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  **Call shape [`vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12737):**

  ```lm2
  ui\terminal\libvterm\vterm_new(input_rows input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-30)

  Source: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_89640449f9e1bbb3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12801)

  This shortcuts are generally discouraged in favour of just using vterm_build()

  **Call shape [`vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12801):**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vterm.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-38)

  Source: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_492ac9a7dec72247).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12876)

  **Call shape [`vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12876):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [screen.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-902)

  Source: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_5ce61d39f0b6a75b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12975)

  **Call shape [`vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12975):**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [state.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2072)

  Source: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_19941ef2b7805c22).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)

[All operator groups](../operators.en.md)
