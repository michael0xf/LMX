# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\terminal`.

A terminal combines a byte stream, screen cells and keyboard events. A line editor adds history and completion; a terminal emulator parses input and reports screen changes through callbacks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libvterm | [Help](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L10689) | A virtual-terminal parser consumes byte sequences without requiring a real terminal window. |
| Isocline | [Help](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9740) | Interactive line editing exposes small character predicates for completion and syntax classification. |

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

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L10415)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_add_completion(cenv := input_cenv; completion := input_completion)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_21b85d747195a51c).

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L10350)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_786036d83e0e4089).

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L10291)

  Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help; delete_before := input_delete_before; delete_after := input_delete_after)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9e8bb2abb1549007).

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L10308)

  In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_add_completions(cenv := input_cenv; prefix := input_prefix; completions := input_completions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_74fe044a4c08fee3).

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L10401)

  Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(cenv := input_cenv; prefix := input_prefix; dir_separator := input_dir_separator; roots := input_roots; extensions := input_extensions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5905a580de9b7c96).

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L10368)

  Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c5092158630d737).

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L10331)

  Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char; escape_char := input_escape_char; quote_chars := input_quote_chars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_348e806bef8cd59e).

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L10380)

  Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_complete_word(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1d78493910db1d65).

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L10012)

  Get the completion argument passed to `ic_set_completer`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_629408f068cd8c4f).

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44).

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L9874)

  Add an entry to the history

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_history_add(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_500d39e44a73e125).

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L10503)

  Clear the history.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_abff5f08250e384c).

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L10510)

  Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7421b425a9a54bdf).

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L10215)

  Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; tokens := input_tokens)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6ec3857fc0d04bd9).

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L9909)

  Read input from the user using rich editing abilities.

  **Result:** the heap allocated input on succes, which should be `free`d by the caller.
  Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

  If the standard input (`stdin`) has no editing capability
  (like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
  the input is read directly from the input stream up to the
  next line without editing capability.
  See also `ic_set_prompt_marker`(), `ic_style_def`()

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_readline(prompt_text := input_prompt_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_209ce23533dedb8d).

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L10254)

  ------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(prompt_text := input_prompt_text; completer := input_completer; completer_arg := input_completer_arg; highlighter := input_highlighter; highlighter_arg := input_highlighter_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3452f8f3be11817e).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Permits duplicate history entries. |
| `fname`, `max_entries` | The history file and entry limit; fname = NULL disables disk persistence, while max_entries = -1 selects the default limit. |
| `delay_ms` | The delay before showing a hint, in milliseconds. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L9801)

  Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a2e86ada4ec39d1c).

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L10023)

  Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(delay_ms := input_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_92c9323cfd89adde).

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L10072)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_history(fname := input_fname; max_entries := input_max_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_614d49baf463b821).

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

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L9775)

  Disable or enable color output (enabled by default). Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_color(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_24d07236d0cdd56d).

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L11117)

  Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(screen := input_screen; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2cffd7d8c381b9e0).

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L11205)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_6d26dc0bcdfb03b0).

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L11282)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(state := input_state; index := input_index; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_487c619a32b5f535).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Closes the style region opened by ic_style_open and restores the preceding style.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L10516)

  End a global style.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_38e0ba10921e93bd).

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def binds a name to a style description; style_open applies a description to an output region, and term_style to subsequent terminal output. |
| `foreground`, `color` | Foreground selects text or background; color is an ANSI index or 0xRRGGBB value in the matching function. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb writes VTermColor to col from idx or input RGB components from 0 to 255. |
| `screen`, `state` | Convert_color_to_rgb uses this screen/state palette and replaces col with its RGB value. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L9976)

  Define or redefine a style.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_style_def(style_name := input_style_name; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f3f2441b053e3a5).

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L9883)

  Start a global style that is only reset when calling a matching ic_style_close().

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_style_open(fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b111cd99f579832a).

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L10061)

  Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(foreground := input_foreground; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3006fe08e240fc02).

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10048)

  Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(foreground := input_foreground; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e466eb5c034acf7b).

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L9985)

  Set text attributes from a style.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9f547aee30db0611).

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L11051)

  Construct a new VTermColor instance representing an indexed color with the given index.

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(col := input_col; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_be609c042b02976e).

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11067)

  Constructs a new VTermColor instance representing the given RGB values.

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(col := input_col; red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_83ea1f683507bbe2).

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10884)

  Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(screen := input_screen; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_045d2378cdbcc563).

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10998)

  Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(state := input_state; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c9ee29f273bbf0e).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `a`, `b`, `attr` | Two input colors to compare, or an attribute ID whose type/value is queried. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent finds a region around cell pos with matching attrs and writes its rectangle to extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State selects terminal state; outputs receive default colors, the palette color at index, or attribute value val. |

Ic_term_get_color_bits takes no arguments and returns the terminal’s supported color depth.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L10495)

  Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fbf6ed1ab4f53088).

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L10733)

  Compares two colours. Returns true if the colors are equal, false otherwise.

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_227a9c57f3389ea0).

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L10697)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(attr := input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f01f95274566fd96).

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L10900)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(screen := input_screen; extent := input_extent; pos := input_pos; attrs := input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_683b0a4f8e541da8).

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L10985)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e04f86b8912a23e).

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L10972)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(state := input_state; index := input_index; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bf437423a05bbe50).

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L10947)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(state := input_state; attr := input_attr; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fa8c8c1620e2089c).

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

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L10084)

  Convenience: character class for digits (`[0-9]`).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_431c8368cb0a34c1).

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L10091)

  Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4f68658d91d0157b).

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L10098)

  Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_383867abf4cdf41d).

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L10105)

  Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_10c607ac1a8c31d5).

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L10112)

  Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b92b4ce8654985ba).

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L10119)

  Convenience: character class for non-separators.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e821a131fb52d595).

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L10126)

  Convenience: character class for non-whitespace `[^ \t\r\n]`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_179df7be17a1b099).

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L10134)

  Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d86adefe37be8572).

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L10141)

  Convenience: character class for whitespace `[ \t\r\n]`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8ef1e0e6a226db6).

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L10177)

  Convenience: If this is a token start, return the length. Otherwise return 0.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_is_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_bfb5c7eccd0dffdb).

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L10743)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a997d3a3397f5c92).

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L10917)

  Neither of these functions NUL-terminate the buffer

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(screen := input_screen; chars := input_chars; len := input_len; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7fa46852b5b4ab83).

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L10933)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(screen := input_screen; str := input_str; len := input_len; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b3d6ef158424b050).

<a id="example-capi_431c8368cb0a34c1"></a>
#### Call template: `ui\terminal\ic_char_is_digit`

Classify the one-byte character 7 as an ASCII digit.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32: s
        c.long: len
        return: c.bool
        run:
            return: ui\terminal\ic_char_is_digit(s := s; len := len)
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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L66)

Test execution status: `NOT_RUN`.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `pos` | Input UTF-8 text and a byte position. Next/prev_char returns the next/previous code point’s byte position. |
| `is_token_char`, `token` | Match_token checks token equality using boundaries defined by is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar sends entered code point c to the terminal with modifier mask mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L10196)

  Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_match_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d6fdec3a5dc59fb4).

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L10154)

  Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_next_char(s := input_s; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9281e5076b28b044).

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L10162)

  ------------------------------------------------------------- String helpers -------------------------------------------------------------

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_prev_char(s := input_s; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7bf81d9788fd6f6e).

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L11348)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(vt := input_vt; c := input_c; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8ba2589fb922ce4e).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Vt selects the terminal; is_utf8 enables or disables UTF-8 parsing of incoming text.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L11359)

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

  Source: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ca8bfde612dab884).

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

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L9946)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_print(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9da3a00da448844b).

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Print formatted with bbcode markup.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1).

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L9952)

  Print with bbcode markup ending with a newline.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_println(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8622c71372dcb45a).

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L10528)

  Flush the terminal output. (happens automatically on newline characters ('\n') as well).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a173d8b3151bc214).

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L10227)

  Write a formatted string to the console.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(fmt := input_fmt; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_642ef950c2bf7970).

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L9958)

  Write a string to the console (and process CSI escape sequences).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_write(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4b36eaa0e0460bc7).

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Write a formatted string to the console. (and process CSI escape sequences)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729).

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L9964)

  Write a string to the console and end with a newline (and process CSI escape sequences).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1e4f6762a2e26e9d).

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L10234)

  Print formatted with bbcode markup.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_vprintf(fmt := input_fmt; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_204c76298c197590).

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L10826)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(dest := input_dest; src := input_src; copycell := input_copycell; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_019a709477c59251).

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L11335)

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

  Source: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1c04d5e5b12cc7e6).

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L11430)

  This too

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(vt := input_vt; buffer := input_buffer; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2f4df65fd6cac47e).

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L11499)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fd754292cb5c7dd3).

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Call template: `ui\terminal\vterm_input_write`

Feed the three ASCII bytes ABC to a new 2-by-4 virtual terminal and check that all three bytes were consumed.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.VTerm: vt
        c.lmx_systems_libvterm_readonly_char_397309c12c: bytes
        size_t: len
        return: size_t
        run:
            return: ui\terminal\vterm_input_write(vt := vt; bytes := bytes; len := len)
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

[LMX example](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L62) · [LMX test](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L89)

Test execution status: `NOT_RUN`.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output-buffer used, free or total byte capacity is queried. |
| `screen`, `pos`, `cell` | Get_cell reads screen cell pos and writes its description to cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L10752)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bc77f92f848ea8a1).

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L10757)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1e940cdd92a9508d).

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L10764)

  These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4189fea112c1b213).

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L10872)

  Copy internal to external representation of a screen cell

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(screen := input_screen; pos := input_pos; cell := input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_785d273718067876).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output bytes are delivered to the handler. |
| `func`, `user` | The callback receives output bytes, their length and user instead of buffering those bytes for output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L11415)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(vt := input_vt; func := input_func; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fcb66b4b84a3f48b).

<a id="purpose-input"></a>
## Input and events

The input stream is parsed into keys, events and control sequences.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal receiving keys, mouse motion or paste boundaries. |
| `key`, `mod` | The VTermKey and modifier mask. |
| `button`, `pressed` | The mouse-button number and new state: true is pressed; false is released. |
| `row`, `col` | The input mouse position in terminal-cell rows and columns. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L11471)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_90536870260477b1).

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L11295)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(vt := input_vt; key := input_key; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f505fd0f1bb22226).

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L11476)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7aa2b2b1cb10b997).

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L11374)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(vt := input_vt; button := input_button; pressed := input_pressed; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_efd529beb786bf8f).

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(vt := input_vt; row := input_row; col := input_col; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e384bf9a2a1a9ce).

<a id="purpose-cursor"></a>
## Cursor and movement

The cursor defines the current position; movement operations respect line or screen dimensions.

| Arguments | Purpose and use |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move updates the rectangle by adding row and column offsets. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect moves rect contents by the given rows/columns. Moverect moves retained content; eraserect clears the exposed area; both receive user. |
| `state`, `cursorpos` | Get_cursorpos writes state’s current cursor position to cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L11081)

  move a rect

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(rect := input_rect; row_delta := input_row_delta; col_delta := input_col_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_458aa5ed4a42d0b0).

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L10845)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(rect := input_rect; downward := input_downward; rightward := input_rightward; moverect := input_moverect; eraserect := input_eraserect; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fccd963344d5302c).

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L11009)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(state := input_state; cursorpos := input_cursorpos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_34ca528ffcc31c4e).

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

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L10470)

  ------------------------------------------------------------- Interface -------------------------------------------------------------

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_f93fe91368a8df4e).

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L10447)

  Set the style of characters starting at position `pos`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_highlight(henv := input_henv; pos := input_pos; count := input_count; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9741ce80f92e34e8).

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L10431)

  Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(henv := input_henv; input := input_input; formatted := input_formatted)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d7f50b7bf1ecd77c).

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L9921)

  Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(s := input_s; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_641e05dcd89c8be1).

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L9928)

  Convenience: does a string `s` starts with a given `prefix` ?

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_starts_with(s := input_s; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687d1351069a49c0).

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L10002)

  Do we already have enough completions and should we return if possible? (for improved latency)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c9430ea973b3a65).

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L9938)

  Duplicate a string using the current memory allocator.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_strdup(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_cbe84f70431e3246).

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L9831)

  Set text attribute to bold.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_bold(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_28cc46224cff211a).

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L10522)

  Call this when done with the terminal functions.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e446d263db9c2f4d).

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L9837)

  Set text attribute to italic.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_italic(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_29f3f8112c79c04e).

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L9843)

  Set text attribute to reverse video.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e1e6569a5de43718).

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L9849)

  Set text attribute to underline.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_underline(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_726446a333202550).

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L10775)

  A handy macro for defaulting values out of builder fields

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_build(builder := input_builder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f1bdb717b32b3dfe).

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L11449)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1a9f4034070d4c76).

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L11458)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_d1da4cd62d5f5846).

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L10710)

  order points by on-screen flow order

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_e5cf20a7d347d0f6).

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L10811)

  true if the rect contains the point

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(r := input_r; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_eaa1e66a9ccf2476).

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L11522)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_faf312a9966e23c4).

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L11527)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a14240399b2d9956).

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L11192)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(state := input_state; mask := input_mask; frag := input_frag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_28bf56124e7472eb).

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

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L9750)

  Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8b28f10be45f8b3b).

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L9757)

  Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80c8c2b51174a179).

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L9763)

  Enable automatic brace insertion (enabled by default).

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e8b4777b3c3a90ca).

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L9769)

  Enable highlighting of matching braces (and error highlight unmatched braces).`

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_15dd6f79bd8d6688).

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L9781)

  Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_622cbac067f022e1).

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L9788)

  Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2a95c471382a3a05).

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L9795)

  Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

  **Result:** the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2322d43fc14d4e73).

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L9809)

  Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

  **Result:** the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_dfc58e9acc2bffe6).

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L9815)

  Disable or enable multi-line input (enabled by default). Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_422d348f9b1d291d).

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L9822)

  Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_98333dcc06c73619).

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L10267)

  Set the default completion handler.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(completer := input_completer; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3393fa33dc42a126).

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L10459)

  Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(highlighter := input_highlighter; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8d62eb5031ab95ec).

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L9859)

  Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(brace_pairs := input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a50a297a2d4013fe).

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L9865)

  Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(brace_pairs := input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80a212c5dc28c113).

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L9893)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(prompt_marker := input_prompt_marker; continuation_prompt_marker := input_continuation_prompt_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8d999215646486a).

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L10035)

  Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(initial_delay_ms := input_initial_delay_ms; followup_delay_ms := input_followup_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6c5fcf7acf42bfcd).

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11321)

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

  Source: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_73924eec648e5832).

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L11308)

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

  Source: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4452c67a1ff86acb).

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L11155)

  Back-compat alias for the brief time it was in 0.3-RC1

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(screen := input_screen; altscreen := input_altscreen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_05c683806eaffc60).

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L11103)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(screen := input_screen; reflow := input_reflow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ed1341e7a5f773e4).

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11130)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(screen := input_screen; callbacks := input_callbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f0098d09cae5d12a).

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L11092)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(screen := input_screen; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_aee53d16e0045d42).

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L11143)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(screen := input_screen; fallbacks := input_fallbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_886cfa9f8a24aec6).

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L11259)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(state := input_state; bold_is_highbright := input_bold_is_highbright)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_11e3f68f71657fea).

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11235)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(state := input_state; callbacks := input_callbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_63fc385ca2cbf368).

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11222)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(state := input_state; callbacks := input_callbacks; user := input_user; buffer := input_buffer; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_da1727c93f89e1a5).

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L11179)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(state := input_state; prop := input_prop; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c3ccc8ff2f4f1e0).

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L11248)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(state := input_state; fallbacks := input_fallbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ea995af0b7f35903).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

P is isocline-allocated memory for ic_free. Vt is the terminal to release with vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L10551)

  Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_free(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687bed36b02f2175).

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L11466)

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

  Source: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_07121186a227ba91).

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

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L10479)

  Get the current continuation prompt marker.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f0f01bf97f0d71a).

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L10485)

  Get the current prompt marker.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2b0d81eabe873216).

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L9996)

  Do we have already some completions?

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_has_completions(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_997c2493e3e5d4c7).

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L10786)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(major := input_major; minor := input_minor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f67aa59dbb9b9df8).

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L10720)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_30fadd04f31dc713).

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L11022)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(vt := input_vt; rowsp := input_rowsp; colsp := input_colsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_04ecb73768a778a9).

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11440)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b56507befabaa18b).

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11486)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c0e2b2ac90c6fc92).

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L11491)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_cd6e95f0fd7d1944).

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L10857)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(screen := input_screen; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1efba1fdf20de5cb).

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L11387)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(vt := input_vt; rows := input_rows; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b7a6ef968218c237).

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11509)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c137b70e854df2ee).

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L10959)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(state := input_state; row := input_row)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fb542d4f37658ab1).

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L11514)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c4a6ca7ba3adeca6).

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

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced).

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L10562)

  Allocate using the current memory allocator.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_malloc(sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5e2f6139bac65a1b).

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L10535)

  ------------------------------------------------------------- Terminal -------------------------------------------------------------

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3957c08faa95c2f2).

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L10541)

  Reset the text attributes.

  **Call shape:**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fd31b148a34a0d13).

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L10798)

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

  Source: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_89640449f9e1bbb3).

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L11039)

  This shortcuts are generally discouraged in favour of just using vterm_build()

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(rows := input_rows; cols := input_cols; funcs := input_funcs; allocdata := input_allocdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_492ac9a7dec72247).

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L11165)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(screen := input_screen; hard := input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_5ce61d39f0b6a75b).

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L11269)

  **Call shape:**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(state := input_state; hard := input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_19941ef2b7805c22).

[All operator groups](../operators.en.md)
