# Терминал

Терминал — библиотеки Isocline и libvterm.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\terminal`.

Терминал объединяет поток байтов, экранные ячейки и события клавиатуры. Редактор строки добавляет историю и completion; эмулятор терминала разбирает входной поток и сообщает об изменениях экрана через callback.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libvterm | [Справка](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L10689) | Парсер виртуального терминала обрабатывает байтовые последовательности без реального окна терминала. |
| Isocline | [Справка](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9740) | Интерактивное редактирование строк и компактные предикаты символов для дополнения и синтаксической классификации. |

## Содержание

- [Редактирование строки, подсказки и история](#purpose-completion)
- [Цвета и атрибуты](#purpose-styles)
- [Текст и символы](#purpose-text)
- [Экран и вывод](#purpose-screen)
- [Ввод и события](#purpose-input)
- [Курсор и перемещение](#purpose-cursor)
- [Сеанс терминала и размеры](#purpose-session)

<a id="purpose-completion"></a>
## Редактирование строки, подсказки и история

Редактор удерживает текущую строку и историю; completion предлагает продолжения ввода.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `cenv` | Окружение текущего дополнения. Completion_arg возвращает данные, заданные при регистрации completer. |
| `completion`, `display`, `help`, `prefix`, `completions` | Completion — вставляемый текст, display/help — подпись и пояснение. Completions — массив строк с завершающим NULL; prefix отбирает варианты или задаёт дополняемую часть. |
| `delete_before`, `delete_after` | Число байтов, удаляемых перед курсором и после него перед вставкой completion. |
| `dir_separator`, `roots`, `extensions` | Поиск файлов получает списки каталогов и расширений, разделённые точкой с запятой. Dir_separator добавляется после завершённого каталога; 0 отключает добавление. |
| `fun`, `is_word_char`, `escape_char`, `quote_chars` | Fun дополняет выделенное слово; is_word_char определяет его границы. Qword_ex дополнительно задаёт символ экранирования и кавычки для вводимого текста. |
| `cursor` | Выходная позиция курсора в байтах в исходном тексте, возвращаемом completion_input. |
| `entry`, `prompt_text` | Entry добавляется в историю; prompt_text — приглашение перед читаемой строкой. |
| `completer`, `completer_arg`, `highlighter`, `highlighter_arg` | Обработчики дополнения и подсветки для одного readline_ex с соответствующими данными. |
| `s`, `pos`, `is_token_char`, `tokens` | Входная строка и позиция токена в байтах. Is_token_char определяет допустимые символы, tokens — список проверяемых строк с завершающим NULL. |

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L10415)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_add_completion(cenv := input_cenv; completion := input_completion)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_21b85d747195a51c).

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L10350)

  In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_786036d83e0e4089).

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L10291)

  Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help; delete_before := input_delete_before; delete_after := input_delete_after)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9e8bb2abb1549007).

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L10308)

  In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_add_completions(cenv := input_cenv; prefix := input_prefix; completions := input_completions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_74fe044a4c08fee3).

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L10401)

  Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(cenv := input_cenv; prefix := input_prefix; dir_separator := input_dir_separator; roots := input_roots; extensions := input_extensions)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5905a580de9b7c96).

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L10368)

  Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c5092158630d737).

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L10331)

  Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char; escape_char := input_escape_char; quote_chars := input_quote_chars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_348e806bef8cd59e).

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L10380)

  Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_complete_word(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1d78493910db1d65).

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L10012)

  Get the completion argument passed to `ic_set_completer`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_629408f068cd8c4f).

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Форма вызова:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Источник: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44).

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L9874)

  Add an entry to the history

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_history_add(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_500d39e44a73e125).

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L10503)

  Clear the history.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_abff5f08250e384c).

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L10510)

  Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7421b425a9a54bdf).

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L10215)

  Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; tokens := input_tokens)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6ec3857fc0d04bd9).

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L9909)

  Read input from the user using rich editing abilities.

  **Результат:** the heap allocated input on succes, which should be `free`d by the caller.
  Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

  If the standard input (`stdin`) has no editing capability
  (like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
  the input is read directly from the input stream up to the
  next line without editing capability.
  See also `ic_set_prompt_marker`(), `ic_style_def`()

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_readline(prompt_text := input_prompt_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_209ce23533dedb8d).

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L10254)

  ------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(prompt_text := input_prompt_text; completer := input_completer; completer_arg := input_completer_arg; highlighter := input_highlighter; highlighter_arg := input_highlighter_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3452f8f3be11817e).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Разрешает сохранять повторяющиеся строки истории. |
| `fname`, `max_entries` | Файл истории и предел записей; fname = NULL отключает сохранение на диск, max_entries = -1 выбирает стандартный предел. |
| `delay_ms` | Задержка перед показом подсказки в миллисекундах. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L9801)

  Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a2e86ada4ec39d1c).

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L10023)

  Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(delay_ms := input_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_92c9323cfd89adde).

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L10072)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_history(fname := input_fname; max_entries := input_max_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_614d49baf463b821).

<a id="purpose-styles"></a>
## Цвета и атрибуты

Атрибуты задают цвет и оформление выводимых символов или экранных ячеек.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Включает или выключает цветной вывод isocline. |
| `screen`, `default_fg`, `default_bg`, `state` | Экран/состояние VTerm и входные цвета текста и фона по умолчанию. |
| `index`, `col` | Индекс палитры и новое значение VTermColor для этой записи. |

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L9775)

  Disable or enable color output (enabled by default). Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_color(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_24d07236d0cdd56d).

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L11117)

  Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(screen := input_screen; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2cffd7d8c381b9e0).

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L11205)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_6d26dc0bcdfb03b0).

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L11282)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(state := input_state; index := input_index; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_487c619a32b5f535).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Закрывает область стиля, открытую ic_style_open, и восстанавливает предшествующий стиль.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L10516)

  End a global style.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_38e0ba10921e93bd).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def связывает имя с описанием стиля; style_open применяет описание к области вывода, term_style — к последующему терминальному выводу. |
| `foreground`, `color` | Foreground выбирает текст или фон; color — индекс ANSI либо RGB-число 0xRRGGBB в соответствующей функции. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb записывает VTermColor в col из индекса idx либо входных RGB-компонентов 0…255. |
| `screen`, `state` | Convert_color_to_rgb использует палитру этого screen/state и заменяет переданный col его RGB-значением. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L9976)

  Define or redefine a style.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_style_def(style_name := input_style_name; fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f3f2441b053e3a5).

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L9883)

  Start a global style that is only reset when calling a matching ic_style_close().

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_style_open(fmt := input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b111cd99f579832a).

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L10061)

  Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(foreground := input_foreground; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3006fe08e240fc02).

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10048)

  Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(foreground := input_foreground; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e466eb5c034acf7b).

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L9985)

  Set text attributes from a style.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9f547aee30db0611).

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L11051)

  Construct a new VTermColor instance representing an indexed color with the given index.

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(col := input_col; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_be609c042b02976e).

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11067)

  Constructs a new VTermColor instance representing the given RGB values.

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(col := input_col; red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_83ea1f683507bbe2).

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10884)

  Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(screen := input_screen; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_045d2378cdbcc563).

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L10998)

  Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(state := input_state; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c9ee29f273bbf0e).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `b`, `attr` | Два входных цвета для сравнения либо ID атрибута для запроса типа/значения. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent ищет область вокруг ячейки pos с совпадающими attrs и записывает найденный прямоугольник в extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State выбирает терминальное состояние; выходы получают цвета по умолчанию, цвет палитры index или значение атрибута val. |

Ic_term_get_color_bits без аргументов возвращает поддерживаемую терминалом глубину цвета.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L10495)

  Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fbf6ed1ab4f53088).

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L10733)

  Compares two colours. Returns true if the colors are equal, false otherwise.

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_227a9c57f3389ea0).

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L10697)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(attr := input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f01f95274566fd96).

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L10900)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(screen := input_screen; extent := input_extent; pos := input_pos; attrs := input_attrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_683b0a4f8e541da8).

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L10985)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e04f86b8912a23e).

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L10972)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(state := input_state; index := input_index; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bf437423a05bbe50).

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L10947)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(state := input_state; attr := input_attr; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fa8c8c1620e2089c).

<a id="purpose-text"></a>
## Текст и символы

Символьные операции различают байтовую запись, кодовую точку и свойства символа.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `len` | Char_is_* проверяет класс одного UTF-8 символа, заданного s и длиной len в байтах. |
| `s`, `pos`, `is_token_char` | Is_token ищет токен в строке s по позиции pos в байтах, используя is_token_char для определения границ. |
| `vt` | Терминал, у которого запрашивается режим UTF-8. |
| `screen`, `chars`, `len`, `rect`, `str` | Из прямоугольника screen извлекаются кодовые точки в chars либо UTF-8 в str. Len — ёмкость в элементах uint32_t для chars и в байтах для str; результат сообщает требуемую длину. Завершающий NUL не добавляется. |

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L10084)

  Convenience: character class for digits (`[0-9]`).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_431c8368cb0a34c1).

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L10091)

  Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4f68658d91d0157b).

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L10098)

  Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_383867abf4cdf41d).

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L10105)

  Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_10c607ac1a8c31d5).

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L10112)

  Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_b92b4ce8654985ba).

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L10119)

  Convenience: character class for non-separators.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e821a131fb52d595).

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L10126)

  Convenience: character class for non-whitespace `[^ \t\r\n]`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_179df7be17a1b099).

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L10134)

  Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d86adefe37be8572).

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L10141)

  Convenience: character class for whitespace `[ \t\r\n]`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(s := input_s; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8ef1e0e6a226db6).

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L10177)

  Convenience: If this is a token start, return the length. Otherwise return 0.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_is_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_bfb5c7eccd0dffdb).

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L10743)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a997d3a3397f5c92).

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L10917)

  Neither of these functions NUL-terminate the buffer

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(screen := input_screen; chars := input_chars; len := input_len; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7fa46852b5b4ab83).

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L10933)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(screen := input_screen; str := input_str; len := input_len; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b3d6ef158424b050).

<a id="example-capi_431c8368cb0a34c1"></a>
#### Шаблон вызова: `ui\terminal\ic_char_is_digit`

Распознавание однобайтового символа 7 как ASCII-цифры.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32: s
        c.long: len
        return: c.bool
        run:
            return: ui\terminal\ic_char_is_digit(s := s; len := len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | A readable one-byte character span beginning with ASCII 7. |
| `len` | `1` — Byte length of the character span. |

Условия этого примера:

- The predicate expects exactly one byte for its ASCII digit class; it is not a general Unicode numeric-category query.
- The input is borrowed only for this call. No terminal initialization or line-read operation is needed.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `pos` | Входной UTF-8 текст и позиция в байтах. Next/prev_char возвращает позицию в байтах следующей/предыдущей кодовой точки. |
| `is_token_char`, `token` | Match_token проверяет совпадение с token, учитывая границы, заданные is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar отправляет терминалу введённую кодовую точку c с маской модификаторов mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L10196)

  Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_match_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d6fdec3a5dc59fb4).

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L10154)

  Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_next_char(s := input_s; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9281e5076b28b044).

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L10162)

  ------------------------------------------------------------- String helpers -------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_prev_char(s := input_s; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_7bf81d9788fd6f6e).

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L11348)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(vt := input_vt; c := input_c; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8ba2589fb922ce4e).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Vt выбирает терминал; is_utf8 включает или выключает UTF-8 при разборе входящего текста.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L11359)

  **Фрагмент исходного примера:**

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

  Источник: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ca8bfde612dab884).

<a id="purpose-screen"></a>
## Экран и вывод

Экранное состояние хранит ячейки и изменённые области, которые выводит приложение.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `fmt`, `varargs`, `args` | Входной текст либо формат с соответствующими значениями для вывода. |
| `vt`, `bytes`, `len`, `buffer` | Input_write читает len входных байтов терминального потока. Output_read записывает до len байтов накопленного ответа терминала в buffer. |
| `dest`, `src`, `copycell`, `user` | Входные прямоугольники назначения и источника; copycell переносит отдельные ячейки, получая user. |
| `screen` | Flush_damage передаёт накопленные изменения экрана зарегистрированному обработчику. |

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L9946)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_print(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9da3a00da448844b).

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Print formatted with bbcode markup.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1).

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L9952)

  Print with bbcode markup ending with a newline.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_println(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8622c71372dcb45a).

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L10528)

  Flush the terminal output. (happens automatically on newline characters ('\n') as well).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a173d8b3151bc214).

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L10227)

  Write a formatted string to the console.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(fmt := input_fmt; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_642ef950c2bf7970).

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L9958)

  Write a string to the console (and process CSI escape sequences).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_write(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_4b36eaa0e0460bc7).

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Write a formatted string to the console. (and process CSI escape sequences)

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729).

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L9964)

  Write a string to the console and end with a newline (and process CSI escape sequences).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_1e4f6762a2e26e9d).

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L10234)

  Print formatted with bbcode markup.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_vprintf(fmt := input_fmt; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_204c76298c197590).

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L10826)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(dest := input_dest; src := input_src; copycell := input_copycell; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_019a709477c59251).

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L11335)

  **Фрагмент исходного примера:**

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

  Источник: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1c04d5e5b12cc7e6).

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L11430)

  This too

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(vt := input_vt; buffer := input_buffer; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_2f4df65fd6cac47e).

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L11499)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fd754292cb5c7dd3).

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Шаблон вызова: `ui\terminal\vterm_input_write`

Передача трёх ASCII-байтов ABC новому виртуальному терминалу 2 × 4 и проверка обработки всех трёх байтов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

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

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `vt` | A valid VTerm created with two rows and four columns, with its state obtained and hard-reset so the cursor begins at row zero, column zero. |
| `bytes` | A readable buffer containing the bytes A, B, C. |
| `len` | `3` — Input byte count. |

Условия этого примера:

- Any installed parser/state callbacks complete synchronously and consume their supplied text; this fixture can use the library's normal state layer.
- The fixture owns the VTerm and frees it with vterm_free. The input buffer is borrowed only during the call.

Проверка ожидает нативный результат: `3`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| The state-layer cursor remains on the first row. | `0` |
| The state-layer cursor advances once per printable ASCII character; this also verifies parsing effects. | `3` |

[Пример LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L62) · [Проверка LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L89)

Статус исполнения проверок: `NOT_RUN`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал для запроса занятого места, свободного места или общей ёмкости выходного буфера в байтах. |
| `screen`, `pos`, `cell` | Get_cell читает ячейку screen в позиции pos и записывает её описание в cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L10752)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_bc77f92f848ea8a1).

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L10757)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1e940cdd92a9508d).

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L10764)

  These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4189fea112c1b213).

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L10872)

  Copy internal to external representation of a screen cell

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(screen := input_screen; pos := input_pos; cell := input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_785d273718067876).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, выходные байты которого получает обработчик. |
| `func`, `user` | Callback получает выходной буфер, его длину и user вместо накопления этих байтов для output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L11415)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(vt := input_vt; func := input_func; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fcb66b4b84a3f48b).

<a id="purpose-input"></a>
## Ввод и события

Поток ввода разбирается в клавиши, события и управляющие последовательности.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, которому передаются нажатия, движение мыши или границы вставки. |
| `key`, `mod` | Клавиша VTermKey и маска модификаторов. |
| `button`, `pressed` | Номер кнопки мыши и её новое состояние: true — нажата, false — отпущена. |
| `row`, `col` | Входная позиция мыши в строках и столбцах терминальных ячеек. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L11471)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_90536870260477b1).

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L11295)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(vt := input_vt; key := input_key; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f505fd0f1bb22226).

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L11476)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_7aa2b2b1cb10b997).

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L11374)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(vt := input_vt; button := input_button; pressed := input_pressed; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_efd529beb786bf8f).

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(vt := input_vt; row := input_row; col := input_col; mod := input_mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_3e384bf9a2a1a9ce).

<a id="purpose-cursor"></a>
## Курсор и перемещение

Курсор задаёт текущую позицию; операции движения учитывают размеры строки или экрана.

| Аргументы | Назначение и применение |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move обновляет прямоугольник, добавляя смещения в строках и столбцах. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect перемещает содержимое rect на заданное число строк/столбцов. Moverect переносит сохранённую область, eraserect очищает освободившуюся; оба получают user. |
| `state`, `cursorpos` | Get_cursorpos записывает текущую позицию курсора state в cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L11081)

  move a rect

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(rect := input_rect; row_delta := input_row_delta; col_delta := input_col_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_458aa5ed4a42d0b0).

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L10845)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(rect := input_rect; downward := input_downward; rightward := input_rightward; moverect := input_moverect; eraserect := input_eraserect; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fccd963344d5302c).

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L11009)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(state := input_state; cursorpos := input_cursorpos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_34ca528ffcc31c4e).

<a id="purpose-session"></a>
## Сеанс терминала и размеры

Сеанс связывает потоки, размеры экрана и callback обработки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `henv`, `pos`, `count`, `style` | Окружение подсветки и участок input, начинающийся в позиции pos, заданной в байтах. Неотрицательный count задаёт число байтов; style — описание оформления участка. |
| `input`, `formatted` | Formatted содержит тот же текст input с добавленной разметкой стилей. После удаления разметки тексты должны совпасть. |
| `s`, `prefix` | Входная строка и проверяемый префикс; strdup создаёт копию s. |
| `cenv` | Stop_completing проверяет, достаточно ли уже найдено вариантов и следует ли завершить поиск. |
| `enable` | Включает или выключает полужирное, курсивное, обратное или подчёркнутое оформление терминала. |
| `builder`, `vt` | Builder описывает создаваемый VTerm; obtain_screen/state получает экран или состояние существующего vt. |
| `a`, `b`, `r`, `p` | Входные позиции для сравнения либо прямоугольник r и позиция p для проверки принадлежности. |
| `state`, `mask`, `frag` | State получает уведомление о фокусе или отправляет выделение. Mask выбирает вид выделения, frag содержит байты и признаки первого/последнего фрагмента. |

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L10470)

  ------------------------------------------------------------- Interface -------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_f93fe91368a8df4e).

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L10447)

  Set the style of characters starting at position `pos`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_highlight(henv := input_henv; pos := input_pos; count := input_count; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_9741ce80f92e34e8).

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L10431)

  Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(henv := input_henv; input := input_input; formatted := input_formatted)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d7f50b7bf1ecd77c).

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L9921)

  Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(s := input_s; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_641e05dcd89c8be1).

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L9928)

  Convenience: does a string `s` starts with a given `prefix` ?

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_starts_with(s := input_s; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687d1351069a49c0).

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L10002)

  Do we already have enough completions and should we return if possible? (for improved latency)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5c9430ea973b3a65).

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L9938)

  Duplicate a string using the current memory allocator.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_strdup(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_cbe84f70431e3246).

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L9831)

  Set text attribute to bold.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_bold(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_28cc46224cff211a).

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L10522)

  Call this when done with the terminal functions.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e446d263db9c2f4d).

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L9837)

  Set text attribute to italic.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_italic(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_29f3f8112c79c04e).

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L9843)

  Set text attribute to reverse video.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e1e6569a5de43718).

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L9849)

  Set text attribute to underline.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_underline(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_726446a333202550).

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L10775)

  A handy macro for defaulting values out of builder fields

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_build(builder := input_builder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f1bdb717b32b3dfe).

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L11449)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1a9f4034070d4c76).

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L11458)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_d1da4cd62d5f5846).

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L10710)

  order points by on-screen flow order

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_e5cf20a7d347d0f6).

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L10811)

  true if the rect contains the point

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(r := input_r; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_eaa1e66a9ccf2476).

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L11522)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_faf312a9966e23c4).

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L11527)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_a14240399b2d9956).

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L11192)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(state := input_state; mask := input_mask; frag := input_frag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_28bf56124e7472eb).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Включает соответствующую настройку isocline: дополнение, подсказки, многострочный ввод, подсветку или поведение скобок. |
| `completer`, `arg`, `highlighter` | Стандартный обработчик дополнения/подсветки и данные для его вызова. |
| `brace_pairs`, `prompt_marker`, `continuation_prompt_marker` | Строка пар скобок либо маркеры основной и продолжающей строк приглашения. |
| `initial_delay_ms`, `followup_delay_ms` | Задержки чтения ESC-последовательности в миллисекундах: перед продолжением после ESC и между следующими байтами. |
| `vt`, `callbacks`, `user`, `screen`, `fallbacks`, `state` | Объект VTerm и таблица его обработчиков; fallbacks обрабатывает нераспознанные последовательности. User передаётся выбранным обработчикам. |
| `emit`, `altscreen`, `reflow`, `bold_is_highbright` | Emit включает передачу NUL обработчику парсера; altscreen разрешает альтернативный экран, reflow — переразмещение строк при изменении размера, bold_is_highbright — яркие цвета для bold. |
| `size` | VTermDamageSize выбирает степень объединения сообщений об изменениях экрана: ячейка, строка или более крупная область. |
| `buffer`, `buflen` | Рабочий буфер передачи выделения и его ёмкость в байтах. |
| `prop`, `val` | Set_termprop получает ID свойства и входное значение соответствующего типа. |

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L9750)

  Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8b28f10be45f8b3b).

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L9757)

  Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80c8c2b51174a179).

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L9763)

  Enable automatic brace insertion (enabled by default).

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e8b4777b3c3a90ca).

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L9769)

  Enable highlighting of matching braces (and error highlight unmatched braces).`

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_15dd6f79bd8d6688).

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L9781)

  Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_622cbac067f022e1).

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L9788)

  Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2a95c471382a3a05).

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L9795)

  Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

  **Результат:** the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2322d43fc14d4e73).

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L9809)

  Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

  **Результат:** the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_dfc58e9acc2bffe6).

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L9815)

  Disable or enable multi-line input (enabled by default). Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_422d348f9b1d291d).

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L9822)

  Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(enable := input_enable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_98333dcc06c73619).

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L10267)

  Set the default completion handler.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(completer := input_completer; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3393fa33dc42a126).

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L10459)

  Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(highlighter := input_highlighter; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_8d62eb5031ab95ec).

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L9859)

  Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(brace_pairs := input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_a50a297a2d4013fe).

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L9865)

  Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(brace_pairs := input_brace_pairs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_80a212c5dc28c113).

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L9893)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(prompt_marker := input_prompt_marker; continuation_prompt_marker := input_continuation_prompt_marker)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_d8d999215646486a).

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L10035)

  Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(initial_delay_ms := input_initial_delay_ms; followup_delay_ms := input_followup_delay_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_6c5fcf7acf42bfcd).

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11321)

  **Фрагмент исходного примера:**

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

  Источник: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_73924eec648e5832).

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L11308)

  Normally NUL, CAN, SUB and DEL are ignored. Setting this true causes them to be emitted by the 'control' callback

  **Фрагмент исходного примера:**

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

  Источник: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_4452c67a1ff86acb).

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L11155)

  Back-compat alias for the brief time it was in 0.3-RC1

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(screen := input_screen; altscreen := input_altscreen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_05c683806eaffc60).

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L11103)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(screen := input_screen; reflow := input_reflow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ed1341e7a5f773e4).

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11130)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(screen := input_screen; callbacks := input_callbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f0098d09cae5d12a).

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L11092)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(screen := input_screen; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_aee53d16e0045d42).

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L11143)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(screen := input_screen; fallbacks := input_fallbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_886cfa9f8a24aec6).

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L11259)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(state := input_state; bold_is_highbright := input_bold_is_highbright)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_11e3f68f71657fea).

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11235)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(state := input_state; callbacks := input_callbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_63fc385ca2cbf368).

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L11222)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(state := input_state; callbacks := input_callbacks; user := input_user; buffer := input_buffer; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_da1727c93f89e1a5).

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L11179)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(state := input_state; prop := input_prop; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_8c3ccc8ff2f4f1e0).

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L11248)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(state := input_state; fallbacks := input_fallbacks; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_ea995af0b7f35903).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

P — память, выделенная isocline, для ic_free. Vt — терминал VTerm для vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L10551)

  Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_free(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_687bed36b02f2175).

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L11466)

  **Фрагмент исходного примера:**

  ```c
    }

    printf("\n");

    close(fd);
    vterm_free(vt);

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

  Источник: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_07121186a227ba91).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `cenv` | Окружение дополнения; Has_completions сообщает, добавлены ли варианты. |
| `major`, `minor` | Версия заголовков libvterm, совместимость которой проверяется с подключённой библиотекой. |
| `prop` | ID свойства VTerm, тип значения которого запрашивается. |
| `vt`, `screen`, `state` | Объект для запроса размеров, данных обработчика или описания строки. |
| `rowsp`, `colsp`, `rows`, `cols` | Get_size записывает число строк/столбцов через rowsp/colsp; set_size принимает новые размеры rows/cols. |
| `pos`, `row` | Позиция ячейки для is_eol либо индекс строки для get_lineinfo. |

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L10479)

  Get the current continuation prompt marker.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5f0f01bf97f0d71a).

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L10485)

  Get the current prompt marker.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2b0d81eabe873216).

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L9996)

  Do we have already some completions?

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_has_completions(cenv := input_cenv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_997c2493e3e5d4c7).

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L10786)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(major := input_major; minor := input_minor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_f67aa59dbb9b9df8).

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L10720)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_30fadd04f31dc713).

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L11022)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(vt := input_vt; rowsp := input_rowsp; colsp := input_colsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_04ecb73768a778a9).

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11440)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(vt := input_vt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b56507befabaa18b).

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11486)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c0e2b2ac90c6fc92).

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L11491)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(screen := input_screen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_cd6e95f0fd7d1944).

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L10857)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(screen := input_screen; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_1efba1fdf20de5cb).

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L11387)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(vt := input_vt; rows := input_rows; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_b7a6ef968218c237).

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L11509)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c137b70e854df2ee).

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L10959)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(state := input_state; row := input_row)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_fb542d4f37658ab1).

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L11514)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_c4a6ca7ba3adeca6).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `_malloc`, `_realloc`, `_free` | Функции пользовательского средства выделения памяти isocline. |
| `sz` | Требуемый размер выделяемой памяти в байтах. |
| `rows`, `cols`, `funcs`, `allocdata` | Размер нового терминала в строках/столбцах; funcs и allocdata задают его пользовательское средство выделения памяти. |
| `screen`, `hard`, `state` | Объект для reset; ненулевой hard выбирает полный сброс, нулевой — мягкий. |

Ic_term_init/reset вызываются без аргументов и подготавливают/сбрасывают оформление терминала.

- [`ui\terminal\ic_init_custom_alloc`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced)

  Initialize with custom allocation functions. This must be called as the first function in a program!

  **Форма вызова:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Источник: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_657f2b3320c8eced).

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L10562)

  Allocate using the current memory allocator.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_malloc(sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_5e2f6139bac65a1b).

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L10535)

  ------------------------------------------------------------- Terminal -------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_3957c08faa95c2f2).

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L10541)

  Reset the text attributes.

  **Форма вызова:**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_fd31b148a34a0d13).

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L10798)

  A convenient shortcut for default cases

  **Фрагмент исходного примера:**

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

  Источник: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_89640449f9e1bbb3).

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L11039)

  This shortcuts are generally discouraged in favour of just using vterm_build()

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(rows := input_rows; cols := input_cols; funcs := input_funcs; allocdata := input_allocdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_492ac9a7dec72247).

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L11165)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(screen := input_screen; hard := input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_5ce61d39f0b6a75b).

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L11269)

  **Форма вызова:**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(state := input_state; hard := input_hard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.md#method-capi_19941ef2b7805c22).

[Все группы операторов](../operators.ru.md)
