# Терминал

Терминал — библиотеки Isocline и libvterm.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\terminal`.

Терминал объединяет поток байтов, экранные ячейки и события клавиатуры. Редактор строки добавляет историю и completion; эмулятор терминала разбирает входной поток и сообщает об изменениях экрана через callback.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libvterm | [Справка](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12222) | Парсер виртуального терминала обрабатывает байтовые последовательности без реального окна терминала. |
| Isocline | [Справка](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L11177) | Интерактивное редактирование строк и компактные предикаты символов для дополнения и синтаксической классификации. |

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

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11662)

  В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. (string завершения копируется по изоклине, ее не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11662):**

  ```lm2
  ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
  Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

  </details>

  **Реализация C:** [completions.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-274)

  Источник: [isocline.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-175) · [Адаптер LMX: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652) · [isocline.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-180) · [Адаптер LMX: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_21b85d747195a51c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:180 (isocline: ic_add_completion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-180) · [Адаптер LMX: ui.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652)

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11704)

  В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. `display` используется для отображения завершения в меню завершения, а `help` отображается, например, для подсказок. По умолчанию оба могут быть `NULL`. (все копируются по изоклине и их не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11704):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
  Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

  </details>

  **Реализация C:** [completions.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-278)

  Источник: [isocline.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-182) · [Адаптер LMX: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689) · [isocline.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-189) · [Адаптер LMX: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_786036d83e0e4089).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:189 (isocline: ic_add_completion_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-189) · [Адаптер LMX: ui.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689)

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11729)

  Примитивное завершение, не может использоваться с большинством трансформаторов (таких как `ic_complete_word` и `ic_complete_qword`). По завершении `delete_before` _bytes_  удаляется перед позицией курсора, `delete_after` _bytes_  удаляется после курсора и, наконец, `completion` вставляется. `display` используется для отображения завершения в меню завершения, а `help` отображается с подсказкой. И `display`, и `help` могут быть NULL. (все копируются по изоклине и их не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11729):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
  Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

  </details>

  **Реализация C:** [completions.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-282)

  Источник: [isocline.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-427) · [Адаптер LMX: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709) · [isocline.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-436) · [Адаптер LMX: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9e8bb2abb1549007).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:436 (isocline: ic_add_completion_prim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-436) · [Адаптер LMX: ui.lm2:11709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709)

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11747)

  В callback завершения (обычно из ic_complete_word()) используйте эту function для добавления дополнений. array `completions` должен завершаться элементом NULL, и все элементы добавляются как дополнения, если они начинаются с `prefix`.

  **Форма вызова [`ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11747):**

  ```lm2
  ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
  Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

  ------------------------------------------------------------- Полные function
  -------------------------------------------------------------

  </details>

  **Реализация C:** [completions.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-265)

  Источник: [completions.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-261) · [isocline.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-191) · [Адаптер LMX: ui.lm2:11734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11734)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_74fe044a4c08fee3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:197 (isocline: ic_add_completions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-197) · [Адаптер LMX: ui.lm2:11734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11734)

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11684)

  Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым (".").

  **Форма вызова [`ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11684):**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым (".").

  Если `extensions` — это NULL, любое расширение будет соответствовать. Каждый корневой каталог должен заканчиваться разделителем каталогов _not_. Если каталог завершен, в конец добавляется `dir_separator`, если это не `0`.

  Обычно `dir_separator` — это `/`, но в системах Windows его можно установить на `\\`. Например: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (здесь уже используется ic_complete_quoted_word(), поэтому не вызывайте его из обработчика слов).

  </details>

  **Реализация C:** [completers.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-673)

  Источник: [isocline.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667) · [isocline.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5905a580de9b7c96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:213 (isocline: ic_complete_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667)

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11792)

  Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются.

  **Форма вызова [`ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11792):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются.

  Например, завершая `hello world`, `fun` всегда просто завершает `hel` или `hello w` до `hello world`, но в зависимости от ввода пользователя он будет завершен как: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` с соответствующими кавычками и escape-символами. Если `is_word_char` — NULL, используется `&ic_char_is_nonseparator` по умолчанию.

  см.: ic_complete_quoted_word() для настройки границы слова, кавычек и т. д.

  </details>

  **Реализация C:** [completers.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-126)

  Источник: [isocline.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-234) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777) · [isocline.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5c5092158630d737).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:251 (isocline: ic_complete_qword)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11772)

  Заполните _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `is_word_char` — это набор символов, которые являются частью "word". Используйте NULL по умолчанию (`&ic_char_is_nonseparator`). `escape_char` — это escape-символ, обычно `\`, но используйте 0, чтобы не было escape-символов. `quote_chars` определяет котировки, используйте NULL для котировок `"\'\""` по умолчанию.

  **Форма вызова [`ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11772):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: ic_complete_word(), который использует значения по умолчанию для `non_word_chars`, `quote_chars`  и `\` для escape-символов.

  </details>

  Источник: [isocline.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752) · [isocline.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-262) · [Адаптер LMX: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_348e806bef8cd59e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:262 (isocline: ic_complete_qword_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-262) · [Адаптер LMX: ui.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752)

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11806)

  Заполните _word_ (т. е. _token_).

  **Форма вызова [`ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11806):**

  ```lm2
  ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполните _word_ (т. е. _token_). Вызывает предоставленную пользователем function `fun` для завершения на текущем _word_. Эту function должны использовать почти все средства завершения, предоставленные пользователем. Если `is_word_char` — NULL, используется значение по умолчанию `&ic_char_is_nonseparator`. `prefix`, переданный в `fun`, модифицируется так, чтобы содержать только текущее слово, а любые результаты из `ic_add_completion` автоматически корректируются для замены этой части. Например, при вводе "hello w" пользователь `fun` получает только `w` и может просто завершить "world", в результате чего получится "hello world" без необходимости учитывать `delete_before` и т. д.

  см.: ic_complete_qword() для завершения цитируемых и экранированных token.

  </details>

  **Реализация C:** [completers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-40)

  Источник: [isocline.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777) · [isocline.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_1d78493910db1d65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:231 (isocline: ic_complete_word)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:11777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12084)

  Получите argument завершения, переданный в `ic_set_completer`.

  **Форма вызова [`ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12084):**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(input_cenv)
  ```

  **Реализация C:** [completions.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-157)

  Источник: [isocline.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-417) · [Адаптер LMX: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077) · [isocline.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-418) · [Адаптер LMX: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_629408f068cd8c4f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:418 (isocline: ic_completion_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-418) · [Адаптер LMX: ui.lm2:12077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077)

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Форма вызова `ic_completion_input`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [isocline.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-415) · [Описание LMX: text_hash_extra_isocline.lmx:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2ba5b3b835203e44).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:415 (isocline: ic_completion_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-415) · [Описание LMX: text_hash_extra_isocline.lmx:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-65)

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11200)

  Добавить запись в историю

  **Форма вызова [`ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11200):**

  ```lm2
  ui\terminal\isocline\ic_history_add(input_entry)
  ```

  **Реализация C:** [isocline.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-215)

  Источник: [isocline.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-140) · [Адаптер LMX: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195) · [isocline.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-141) · [Адаптер LMX: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_500d39e44a73e125).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:141 (isocline: ic_history_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-141) · [Адаптер LMX: ui.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195)

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12006)

  Очистите историю.

  **Форма вызова [`ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12006):**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  **Реализация C:** [isocline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-220)

  Источник: [isocline.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-137) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_abff5f08250e384c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:138 (isocline: ic_history_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12013)

  Удалить последнюю запись в истории. Последний возвращенный ввод из ic_readline() автоматически добавляется в историю; эта function удаляет его.

  **Форма вызова [`ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12013):**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  **Реализация C:** [isocline.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-210)

  Источник: [isocline.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-133) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-135) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_7421b425a9a54bdf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:135 (isocline: ic_history_remove_last)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-135) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11569)

  Удобство: совпадают ли какие-либо из указанных token? Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0. а `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 4.

  **Форма вызова [`ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11569):**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство: совпадают ли какие-либо из указанных token?
  Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte).
  Гарантирует несовпадение префиксов или суффиксов.
  Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0.

  </details>

  **Реализация C:** [stringbuf.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1045)

  Источник: [stringbuf.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1041) · [isocline.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-502) · [Адаптер LMX: ui.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11555)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_6ec3857fc0d04bd9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:506 (isocline: ic_match_any_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-506) · [Адаптер LMX: ui.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11555)

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11235)

  Прочитайте вводимые пользователем данные, используя широкие возможности редактирования.

  **Результат:** в heap выделяются входные данные в случае успеха, которые вызывающей стороной должны быть `free`d.
  Возвращает NULL в случае ошибки или если пользователь нажал ctrl+d или ctrl+c.

  Если стандартный ввод (`stdin`) не имеет возможности редактирования (например, тупой терминал (например, `TERM`=`dumb`), , работающий в отладочной программе, канале или перенаправленном файле и т. д.), ввод считывается непосредственно из input stream до следующей строки без возможности редактирования.
  См. также `ic_set_prompt_marker`(), `ic_style_def`().

  **Форма вызова [`ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11235):**

  ```lm2
  ui\terminal\isocline\ic_readline(input_prompt_text)
  ```

  <a id="worked-capi_209ce23533dedb8d"></a>
  **Пример на LMX · `ic_readline`**

  Сохраним адрес, возвращённый `ic_readline`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := ui\terminal\isocline\ic_readline(prompt_text)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: ic_set_prompt_marker(), ic_style_def()

  </details>

  **Реализация C:** [isocline.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-58)

  Источник: [isocline.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-51) · [Адаптер LMX: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223) · [isocline.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-64) · [Адаптер LMX: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_209ce23533dedb8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:64 (isocline: ic_readline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-64) · [Адаптер LMX: ui.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223)

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11589)

  ------------------------------------------------------------ Линия чтения с временным заполнителем и маркером -------------------------------------------------------------

  **Форма вызова [`ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11589):**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
  ```

  **Реализация C:** [isocline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-459)

  Источник: [isocline.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-455) · [isocline.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-309) · [Адаптер LMX: ui.lm2:11574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11574)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3452f8f3be11817e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:309 (isocline: ic_readline_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-309) · [Адаптер LMX: ui.lm2:11574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11574)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Разрешает сохранять повторяющиеся строки истории. |
| `fname`, `max_entries` | Файл истории и предел записей; fname = NULL отключает сохранение на диск, max_entries = -1 выбирает стандартный предел. |
| `delay_ms` | Задержка перед показом подсказки в миллисекундах. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L11914)

  Отключить или включить дублирование записей в истории (по умолчанию отключено). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L11914):**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
  ```

  <a id="worked-capi_a2e86ada4ec39d1c"></a>
  **Пример на LMX · `ic_enable_history_duplicates`**

  Сохраним ответ `ic_enable_history_duplicates` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_history_duplicates(enable)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [isocline.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-200)

  Источник: [isocline.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-346) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a2e86ada4ec39d1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:348 (isocline: ic_enable_history_duplicates)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  Установите задержку в миллисекундах перед отображением подсказки. Может быть нулевым. (500 мс по умолчанию).

  **Форма вызова [`ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11402):**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
  ```

  **Реализация C:** [isocline.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-253)

  Источник: [isocline.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-374) · [Адаптер LMX: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396) · [isocline.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-375) · [Адаптер LMX: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_92c9323cfd89adde).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:375 (isocline: ic_set_hint_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-375) · [Адаптер LMX: ui.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396)

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11426)

  **Форма вызова [`ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11426):**

  ```lm2
  ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
  ```

  **Реализация C:** [isocline.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-205)

  Источник: [isocline.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-131) · [Адаптер LMX: ui.lm2:11420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11420)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_614d49baf463b821).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:131 (isocline: ic_set_history)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-131) · [Адаптер LMX: ui.lm2:11420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11420)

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

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L11888)

  Отключите или включите цветной вывод (включено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L11888):**

  ```lm2
  ui\terminal\isocline\ic_enable_color(input_enable)
  ```

  <a id="worked-capi_24d07236d0cdd56d"></a>
  **Пример на LMX · `ic_enable_color`**

  Сохраним ответ `ic_enable_color` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_color(enable)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [isocline.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-195)

  Источник: [isocline.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-342) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-344) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_24d07236d0cdd56d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:344 (isocline: ic_enable_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-344) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12694)

  Аналогично vterm_state_set_default_colors(), но также сбрасывает цвета в экранном buffer(ах).

  **Форма вызова [`vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12694):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
  ```

  **Реализация C:** [screen.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1172)

  Источник: [vterm.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-608) · [Адаптер LMX: ui.lm2:12685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12685) · [vterm.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-612) · [Адаптер LMX: ui.lm2:12685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12685)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_2cffd7d8c381b9e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12797)

  **Форма вызова [`vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12797):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
  ```

  **Реализация C:** [pen.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-242)

  Источник: [vterm.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-469) · [Адаптер LMX: ui.lm2:12789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12789)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_6d26dc0bcdfb03b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12784)

  **Форма вызова [`vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12784):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
  ```

  **Реализация C:** [pen.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-257)

  Источник: [vterm.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-470) · [Адаптер LMX: ui.lm2:12776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12776)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_487c619a32b5f535).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Закрывает область стиля, открытую ic_style_open, и восстанавливает предшествующий стиль.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12019)

  Покончить с глобальным стилем.

  **Форма вызова [`ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12019):**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  <a id="worked-capi_38e0ba10921e93bd"></a>
  **Пример на LMX · `ic_style_close`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui\terminal\isocline\ic_style_close()
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ic_style_close`.

  **Реализация C:** [isocline.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-143)

  Источник: [isocline.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-116) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-117) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_38e0ba10921e93bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:117 (isocline: ic_style_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-117) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def связывает имя с описанием стиля; style_open применяет описание к области вывода, term_style — к последующему терминальному выводу. |
| `foreground`, `color` | Foreground выбирает текст или фон; color — индекс ANSI либо RGB-число 0xRRGGBB в соответствующей функции. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb записывает VTermColor в col из индекса idx либо входных RGB-компонентов 0…255. |
| `screen`, `state` | Convert_color_to_rgb использует палитру этого screen/state и заменяет переданный col его RGB-значением. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11302)

  Определите или переопределите стиль.

  **Форма вызова [`ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11302):**

  ```lm2
  ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
  ```

  **Реализация C:** [isocline.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-133)

  Источник: [isocline.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-106) · [Адаптер LMX: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294) · [isocline.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-111) · [Адаптер LMX: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5f3f2441b053e3a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:111 (isocline: ic_style_def)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-111) · [Адаптер LMX: ui.lm2:11294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294)

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11209)

  Запустите глобальный стиль, который сбрасывается только при вызове соответствующего ic_style_close().

  **Форма вызова [`ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11209):**

  ```lm2
  ui\terminal\isocline\ic_style_open(input_fmt)
  ```

  <a id="worked-capi_b111cd99f579832a"></a>
  **Пример на LMX · `ic_style_open`**

  Посчитаем вызовы `ic_style_open` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\terminal\isocline\ic_style_open(fmt)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [isocline.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-138)

  Источник: [isocline.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-113) · [Адаптер LMX: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204) · [isocline.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-114) · [Адаптер LMX: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_b111cd99f579832a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:114 (isocline: ic_style_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-114) · [Адаптер LMX: ui.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204)

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11621)

  Установите для атрибута текста index цветовой палитры ansi между 0 и 255 (или 256 для цвета ANSI "default" ). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

  **Форма вызова [`ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11621):**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
  ```

  **Реализация C:** [isocline.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-440)

  Источник: [isocline.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-560) · [Адаптер LMX: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613) · [isocline.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-562) · [Адаптер LMX: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3006fe08e240fc02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:562 (isocline: ic_term_color_ansi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-562) · [Адаптер LMX: ui.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613)

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11634)

  Установите текстовый атрибут на цвет 24-bit RGB (между `0x000000` и `0xFFFFFF`). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

  **Форма вызова [`ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11634):**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
  ```

  **Реализация C:** [isocline.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-447)

  Источник: [isocline.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-564) · [Адаптер LMX: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626) · [isocline.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-566) · [Адаптер LMX: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e466eb5c034acf7b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:566 (isocline: ic_term_color_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-566) · [Адаптер LMX: ui.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626)

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11311)

  Установите атрибуты текста из стиля.

  **Форма вызова [`ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11311):**

  ```lm2
  ui\terminal\isocline\ic_term_style(input_style)
  ```

  **Реализация C:** [isocline.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-408)

  Источник: [isocline.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-545) · [Адаптер LMX: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306) · [isocline.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-546) · [Адаптер LMX: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9f547aee30db0611).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:546 (isocline: ic_term_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-546) · [Адаптер LMX: ui.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306)

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12606)

  Создайте новый instance VTermColor, представляющий индексированный цвет с заданным index.

  **Форма вызова [`vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12606):**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
  ```

  **Реализация в заголовке:** [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12599)

  Источник: [vterm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-195) · [Адаптер LMX: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12599) · [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12599)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_be609c042b02976e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12622)

  Создает новый instance VTermColor, представляющий заданные значения RGB.

  **Форма вызова [`vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12622):**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
  ```

  **Реализация в заголовке:** [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-186) · [Адаптер LMX: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12611)

  Источник: [vterm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-183) · [Адаптер LMX: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12611) · [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-186) · [Адаптер LMX: ui.lm2:12611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12611)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_83ea1f683507bbe2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13030)

  То же, что vterm_state_convert_color_to_rgb(), но вместо instance `state` принимает instance `screen`.

  **Форма вызова [`vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13030):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
  ```

  **Реализация C:** [screen.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1155)

  Источник: [vterm.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-602) · [Адаптер LMX: ui.lm2:13023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13023) · [vterm.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-606) · [Адаптер LMX: ui.lm2:13023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13023)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_045d2378cdbcc563).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13134)

  Проверяет, что данный цвет `col` действительно является цветом RGB. После завершения этой function VTERM_COLOR_IS_RGB(col) вернет true, а все остальные flag, хранящиеся в `col->type`, будут сброшены.

  **Форма вызова [`vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13134):**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
  ```

  **Реализация C:** [pen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-263)

  Источник: [vterm.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-478) · [Адаптер LMX: ui.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13126) · [vterm.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-488) · [Адаптер LMX: ui.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13126)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_8c9ee29f273bbf0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `b`, `attr` | Два входных цвета для сравнения либо ID атрибута для запроса типа/значения. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent ищет область вокруг ячейки pos с совпадающими attrs и записывает найденный прямоугольник в extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State выбирает терминальное состояние; выходы получают цвета по умолчанию, цвет палитры index или значение атрибута val. |

Ic_term_get_color_bits без аргументов возвращает поддерживаемую терминалом глубину цвета.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L11988)

  Получите палитру, используемую терминалом: обычно она инициализируется из переменной среды COLORTERM. Возможные значения COLORTERM для каждой палитры указаны в скобках.

  **Форма вызова [`ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L11988):**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - 1: монохромный terminal (`monochrome`)
  - 3: старый ANSI terminal с 8 цветами; bold используется для ярких цветов (`8color`/`3bit`)
  - 4: обычный ANSI terminal с 16 цветами.     (`16color`/`4bit`)
  - 8: terminal с палитрой ANSI из 256 цветов.     (`256color`/`8bit`)
  - 24: true-color terminal с полным набором RGB цветов. (`truecolor`/`24bit`/`direct`)

  </details>

  **Реализация C:** [isocline.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-414)

  Источник: [isocline.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-571) · [Адаптер LMX: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981) · [isocline.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-580) · [Адаптер LMX: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_fbf6ed1ab4f53088).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:580 (isocline: ic_term_get_color_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-580) · [Адаптер LMX: ui.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981)

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13314)

  Сравнивает два цвета. Возвращает true, если цвета равны, и false в противном случае.

  **Форма вызова [`vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13314):**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
  ```

  <a id="worked-capi_227a9c57f3389ea0"></a>
  **Пример на LMX · `vterm_color_is_equal`**

  Сохраним ответ `vterm_color_is_equal` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := ui\terminal\libvterm\vterm_color_is_equal(a b)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pen.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-211)

  Источник: [vterm.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-205) · [Адаптер LMX: ui.lm2:13306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13306) · [vterm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-208) · [Адаптер LMX: ui.lm2:13306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13306)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_227a9c57f3389ea0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12270)

  **Форма вызова [`vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12270):**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(input_attr)
  ```

  **Реализация C:** [vterm.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-266)

  Источник: [vterm.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-618) · [Адаптер LMX: ui.lm2:12265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12265)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f01f95274566fd96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13046)

  **Форма вызова [`vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13046):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
  ```

  **Реализация C:** [screen.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1127)

  Источник: [vterm.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-596) · [Адаптер LMX: ui.lm2:13035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13035)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_683b0a4f8e541da8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13148)

  **Форма вызова [`vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13148):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
  ```

  **Реализация C:** [pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-231)

  Источник: [vterm.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-467) · [Адаптер LMX: ui.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13139)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_3e04f86b8912a23e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13121)

  **Форма вызова [`vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13121):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
  ```

  **Реализация C:** [pen.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-237)

  Источник: [vterm.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-468) · [Адаптер LMX: ui.lm2:13112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13112)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_bf437423a05bbe50).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13094)

  **Форма вызова [`vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13094):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
  ```

  **Реализация C:** [pen.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-551)

  Источник: [vterm.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-472) · [Адаптер LMX: ui.lm2:13084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13084)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fa8c8c1620e2089c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11438)

  Удобство: class символов для цифр (`[0-9]`).

  **Форма вызова [`ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11438):**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-977)

  Источник: [stringbuf.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-976) · [isocline.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-479) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_431c8368cb0a34c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:480 (isocline: ic_char_is_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-480) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11445)

  Удобство: class символов для букв имени файла (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Форма вызова [`ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11445):**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство: class символов для букв имени файла (`[^ \t\r\n`@$><=;|&{(]`).

  </details>

  **Реализация C:** [stringbuf.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1005)

  Источник: [stringbuf.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1004) · [isocline.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-488) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_4f68658d91d0157b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:489 (isocline: ic_char_is_filename_letter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-489) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11452)

  Удобство: class символов для шестнадцатеричных цифр (`[A-Fa-f0-9]`).

  **Форма вызова [`ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11452):**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-984)

  Источник: [stringbuf.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-983) · [isocline.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-482) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_383867abf4cdf41d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:483 (isocline: ic_char_is_hexdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-483) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11459)

  Удобство: class символов для букв-идентификаторов (`[A-Za-z0-9_-]` и любой юникод > 0x80).

  **Форма вызова [`ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11459):**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-998)

  Источник: [stringbuf.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-997) · [isocline.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-485) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_10c607ac1a8c31d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:486 (isocline: ic_char_is_idletter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-486) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11466)

  Удобство: class символов для букв (`[A-Za-z]` и любой юникод >0x80).

  **Форма вызова [`ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11466):**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-991)

  Источник: [stringbuf.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-990) · [isocline.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-476) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_b92b4ce8654985ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:477 (isocline: ic_char_is_letter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-477) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11473)

  Удобство: class символов для неразделителей.

  **Форма вызова [`ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11473):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-971)

  Источник: [stringbuf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-970) · [isocline.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-473) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e821a131fb52d595).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:474 (isocline: ic_char_is_nonseparator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-474) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11480)

  Удобство: class символов для непробельных `[^ \t\r\n]`.

  **Форма вызова [`ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11480):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
  ```

  **Реализация C:** [stringbuf.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-959)

  Источник: [stringbuf.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-958) · [isocline.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-465) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_179df7be17a1b099).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:466 (isocline: ic_char_is_nonwhite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-466) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11488)

  Удобство: class символов для разделителей. (``[ \t\r\n,.;:/\\(){}\[\]]``.) Используется для границ слов на изоклине.

  **Форма вызова [`ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11488):**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство: class символов для разделителей `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

  </details>

  **Реализация C:** [stringbuf.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-964)

  Источник: [stringbuf.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-963) · [isocline.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-468) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d86adefe37be8572).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:471 (isocline: ic_char_is_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-471) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11495)

  Удобство: class символов для пробелов `[ \t\r\n]`.

  **Форма вызова [`ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11495):**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(input_s input_len)
  ```

  <a id="worked-capi_d8ef1e0e6a226db6"></a>
  **Пример на LMX · `ic_char_is_white`**

  Сохраним ответ `ic_char_is_white` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_char_is_white(s len)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [stringbuf.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-952)

  Источник: [stringbuf.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-951) · [isocline.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-462) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d8ef1e0e6a226db6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:463 (isocline: ic_char_is_white)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-463) · [Адаптер LMX: ui.lm2:11430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11531)

  Удобство: если это начало token, верните длину. В противном случае верните 0.

  **Форма вызова [`ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11531):**

  ```lm2
  ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство: если это начало token, возвращает длину (или <= 0, если не найден).

  </details>

  **Реализация C:** [stringbuf.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1012)

  Источник: [stringbuf.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1011) · [isocline.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-492) · [Адаптер LMX: ui.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11521)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_bfb5c7eccd0dffdb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:493 (isocline: ic_is_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-493) · [Адаптер LMX: ui.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11521)

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13280)

  **Форма вызова [`vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13280):**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(input_vt)
  ```

  **Реализация C:** [vterm.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-128)

  Источник: [vterm.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-350) · [Адаптер LMX: ui.lm2:13275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13275)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_a997d3a3397f5c92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13079)

  Ни одна из этих function NUL-завершает buffer

  **Форма вызова [`vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13079):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
  ```

  **Реализация C:** [screen.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-960)

  Источник: [vterm.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-575) · [Адаптер LMX: ui.lm2:13067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13067) · [vterm.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-576) · [Адаптер LMX: ui.lm2:13067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13067)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_7fa46852b5b4ab83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13062)

  **Форма вызова [`vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13062):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
  ```

  **Реализация C:** [screen.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-965)

  Источник: [vterm.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-577) · [Адаптер LMX: ui.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13051)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b3d6ef158424b050).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_431c8368cb0a34c1"></a>
#### Пример на LMX · `ic_char_is_digit`

Передадим Isocline один байт ASCII с символом `7`. Проверим, можно ли использовать этот символ как цифру.

```lm2
IsDigit:
    const: @char: text
    return: native_bool
    run:
        long: length := 1
        return: ui\terminal\isocline\ic_char_is_digit(text length)
```

Результат истинен. Для получения значения 7 останется вычесть код символа `0`.

[`ic_char_is_digit`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_431c8368cb0a34c1) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L67)

**Практические примеры**

- [Перемещаться по символам строки UTF-8](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#scenario-more_systems_isocline_utf8_positions)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `pos` | Входной UTF-8 текст и позиция в байтах. Next/prev_char возвращает позицию в байтах следующей/предыдущей кодовой точки. |
| `is_token_char`, `token` | Match_token проверяет совпадение с token, учитывая границы, заданные is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar отправляет терминалу введённую кодовую точку c с маской модификаторов mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11550)

  Удобство: соответствует ли это указанному token? Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0. а `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` возвращает 3.

  **Форма вызова [`ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11550):**

  ```lm2
  ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство: соответствует ли это указанному token?
  Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte).
  Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0.

  </details>

  **Реализация C:** [stringbuf.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1030)

  Источник: [stringbuf.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1027) · [isocline.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-495) · [Адаптер LMX: ui.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11536)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d6fdec3a5dc59fb4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:499 (isocline: ic_match_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-499) · [Адаптер LMX: ui.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11536)

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11508)

  Удобство: возвращает позицию следующей code point в string UTF-8  `s` из позиции `pos`. Возвращает `-1`, если `pos < 0` или `pos >= strlen(s)` (или другие ошибки).

  **Форма вызова [`ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11508):**

  ```lm2
  ui\terminal\isocline\ic_next_char(input_s input_pos)
  ```

  **Реализация C:** [stringbuf.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-926)

  Источник: [isocline.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-451) · [Адаптер LMX: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499) · [isocline.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-453) · [Адаптер LMX: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9281e5076b28b044).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:453 (isocline: ic_next_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-453) · [Адаптер LMX: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

  <a id="scenario-more_systems_isocline_utf8_positions"></a>
  **Перемещаться по символам строки UTF-8**

  В строке «Aé猫» кодовые точки занимают один, два и три байта. Попросим isocline найти границы следующего и предыдущего символа.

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

  Смещения вперёд равны 1, 3 и 6, назад — 3, 1 и 0. Попытка выйти за конец или начало возвращает −1.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.lm3&lang=ru&ref=main#line-1)

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11516)

  ------------------------------------------------------------- Строковые помощники -------------------------------------------------------------

  **Форма вызова [`ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11516):**

  ```lm2
  ui\terminal\isocline\ic_prev_char(input_s input_pos)
  ```

  <a id="worked-capi_7bf81d9788fd6f6e"></a>
  **Пример на LMX · `ic_prev_char`**

  Сверим ответ `ic_prev_char` с контрольным значением `expected` того же типа.

  ```lm2
  long: observed := ui\terminal\isocline\ic_prev_char(s pos)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [stringbuf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-918)

  Источник: [stringbuf.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-914) · [isocline.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-449) · [Адаптер LMX: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_7bf81d9788fd6f6e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:449 (isocline: ic_prev_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-449) · [Адаптер LMX: ui.lm2:11499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L12991)

  **Форма вызова [`vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L12991):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
  ```

  **Реализация C:** [keyboard.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-7)

  Источник: [vterm.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-368) · [Адаптер LMX: ui.lm2:12983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12983)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_8ba2589fb922ce4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Vt выбирает терминал; is_utf8 включает или выключает UTF-8 при разборе входящего текста.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L12880)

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

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L12880):**

  ```lm2
  ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
  ```

  <a id="worked-capi_ca8bfde612dab884"></a>
  **Пример на LMX · `vterm_set_utf8`**

  Вызовем `vterm_set_utf8` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\terminal\libvterm\vterm_set_utf8(vt is_utf8)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [vterm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-133)

  Источник: [vterm.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-351) · [Адаптер LMX: ui.lm2:12874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12874) · [vterm-dump.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_ca8bfde612dab884).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11272)

  **Форма вызова [`ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11272):**

  ```lm2
  ui\terminal\isocline\ic_print(input_s)
  ```

  **Реализация C:** [isocline.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-123)

  Источник: [isocline.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9da3a00da448844b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:92 (isocline: ic_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Печать в формате с разметкой bbcode.

  **Форма вызова `ic_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: ic_print()

  </details>

  **Реализация C:** [isocline.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-111)

  Источник: [isocline.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-98) · [Описание LMX: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101) · [isocline.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-100) · [Описание LMX: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2e76b63a2d3af3e1).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:100 (isocline: ic_printf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-100) · [Описание LMX: text_hash_extra_isocline.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101)

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11278)

  Печать с разметкой bbcode, заканчивающейся новой строкой.

  **Форма вызова [`ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11278):**

  ```lm2
  ui\terminal\isocline\ic_println(input_s)
  ```

  <a id="worked-capi_8622c71372dcb45a"></a>
  **Пример на LMX · `ic_println`**

  Посчитаем вызовы `ic_println` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\terminal\isocline\ic_println(s)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: ic_print()

  </details>

  **Реализация C:** [isocline.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-128)

  Источник: [isocline.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-94) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-96) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8622c71372dcb45a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:96 (isocline: ic_println)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-96) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12031)

  Промойте выход терминала. (также происходит автоматически с символами новой строки ('\n')).

  **Форма вызова [`ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12031):**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  **Реализация C:** [isocline.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-371)

  Источник: [isocline.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-527) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-529) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a173d8b3151bc214).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:529 (isocline: ic_term_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-529) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11601)

  Запишите форматированную string в консоль.

  **Форма вызова [`ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11601):**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
  ```

  **Реализация C:** [isocline.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-396)

  Источник: [isocline.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-542) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594) · [isocline.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-543) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_642ef950c2bf7970).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:543 (isocline: ic_term_vwritef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-543) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11284)

  Запишите string в консоль (и обработайте escape-последовательности CSI).

  **Форма вызова [`ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11284):**

  ```lm2
  ui\terminal\isocline\ic_term_write(input_s)
  ```

  **Реализация C:** [isocline.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-377)

  Источник: [isocline.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-531) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-532) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_4b36eaa0e0460bc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:532 (isocline: ic_term_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-532) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Запишите форматированную string в консоль. (и обрабатывать escape-последовательности CSI)

  **Форма вызова `ic_term_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [isocline.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-389)

  Источник: [isocline.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-538) · [Описание LMX: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134) · [isocline.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-540) · [Описание LMX: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e01127a75d27b729).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:540 (isocline: ic_term_writef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-540) · [Описание LMX: text_hash_extra_isocline.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134)

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11290)

  Напишите string в консоль и завершите ее новой string (и обработайте escape-последовательности CSI).

  **Форма вызова [`ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11290):**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(input_s)
  ```

  **Реализация C:** [isocline.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-383)

  Источник: [isocline.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-534) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-536) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_1e4f6762a2e26e9d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:536 (isocline: ic_term_writeln)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-536) · [Адаптер LMX: ui.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11608)

  Печать в формате с разметкой bbcode.

  **Форма вызова [`ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11608):**

  ```lm2
  ui\terminal\isocline\ic_vprintf(input_fmt input_args)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: ic_print

  </details>

  **Реализация C:** [isocline.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-118)

  Источник: [isocline.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-102) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594) · [isocline.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-104) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_204c76298c197590).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:104 (isocline: ic_vprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-104) · [Адаптер LMX: ui.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12556)

  **Форма вызова [`vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12556):**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
  ```

  **Реализация C:** [vterm.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-374)

  Источник: [vterm.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-628) · [Адаптер LMX: ui.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12545)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_019a709477c59251).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L12869)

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

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L12869):**

  ```lm2
  ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
  ```

  **Реализация C:** [parser.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-111)

  Источник: [vterm.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:12860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12860) · [vterm-dump.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1c04d5e5b12cc7e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L12964)

  Это тоже

  **Форма вызова [`vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L12964):**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
  ```

  **Реализация C:** [vterm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-251)

  Источник: [vterm.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-365) · [Адаптер LMX: ui.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12954) · [vterm.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-366) · [Адаптер LMX: ui.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12954)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_2f4df65fd6cac47e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13242)

  **Форма вызова [`vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13242):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
  ```

  **Реализация C:** [screen.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1074)

  Источник: [vterm.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-570) · [Адаптер LMX: ui.lm2:13238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13238)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fd754292cb5c7dd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Пример на LMX · `vterm_input_write`

На пустом экране терминала размером две строки по четыре позиции выведем три байта `ABC`. Курсор стоит в начале первой строки.

```lm2
WriteCaption:
    @ui\terminal\libvterm\VTerm: terminal
    const: @char: bytes
    return: size_t
    run:
        size_t: length := 3
        return: ui\terminal\libvterm\vterm_input_write(terminal bytes length)
```

Терминал принимает все 3 байта. В первой строке остаётся ещё одна свободная позиция.

[`vterm_input_write`](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1c04d5e5b12cc7e6) · [Исходные данные](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L90)

**Практические примеры**

- [Применить возврат каретки к экрану терминала](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#scenario-more_systems_terminal_cursor)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал для запроса занятого места, свободного места или общей ёмкости выходного буфера в байтах. |
| `screen`, `pos`, `cell` | Get_cell читает ячейку screen в позиции pos и записывает её описание в cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13289)

  **Форма вызова [`vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13289):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
  ```

  **Реализация C:** [vterm.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-241)

  Источник: [vterm.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-362) · [Адаптер LMX: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_bc77f92f848ea8a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13294)

  **Форма вызова [`vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13294):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
  ```

  **Реализация C:** [vterm.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-246)

  Источник: [vterm.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-363) · [Адаптер LMX: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1e940cdd92a9508d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13301)

  Эти буферные function работают только в том случае, если не установлен выходной callback. Они устарели и будут удалены в более поздней версии.

  **Форма вызова [`vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13301):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
  ```

  <a id="worked-capi_4189fea112c1b213"></a>
  **Пример на LMX · `vterm_output_get_buffer_size`**

  Сравним результат `vterm_output_get_buffer_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := ui\terminal\libvterm\vterm_output_get_buffer_size(vt)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [vterm.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-236)

  Источник: [vterm.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-359) · [Адаптер LMX: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13284) · [vterm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-361) · [Адаптер LMX: ui.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_4189fea112c1b213).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13018)

  Копирование внутреннего представления ячейки экрана во внешнее

  **Форма вызова [`vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13018):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
  ```

  **Реализация C:** [screen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-971)

  Источник: [screen.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-970) · [vterm.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-598) · [Адаптер LMX: ui.lm2:13008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13008)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_785d273718067876).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, выходные байты которого получает обработчик. |
| `func`, `user` | Callback получает выходной буфер, его длину и user вместо накопления этих байтов для output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L12949)

  **Форма вызова [`vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L12949):**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
  ```

  <a id="worked-capi_fcb66b4b84a3f48b"></a>
  **Пример на LMX · `vterm_output_set_callback`**

  Вызовем `vterm_output_set_callback` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\terminal\libvterm\vterm_output_set_callback(vt func user)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [vterm.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-138)

  Источник: [vterm.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-357) · [Адаптер LMX: ui.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12941)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fcb66b4b84a3f48b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-input"></a>
## Ввод и события

Поток ввода разбирается в клавиши, события и управляющие последовательности.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, которому передаются нажатия, движение мыши или границы вставки. |
| `key`, `mod` | Клавиша VTermKey и маска модификаторов. |
| `button`, `pressed` | Номер кнопки мыши и её новое состояние: true — нажата, false — отпущена. |
| `row`, `col` | Входная позиция мыши в строках и столбцах терминальных ячеек. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13214)

  **Форма вызова [`vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13214):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
  ```

  <a id="worked-capi_90536870260477b1"></a>
  **Пример на LMX · `vterm_keyboard_end_paste`**

  Посчитаем вызовы `vterm_keyboard_end_paste` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\terminal\libvterm\vterm_keyboard_end_paste(vt)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [keyboard.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-222)

  Источник: [vterm.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_90536870260477b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L12855)

  **Форма вызова [`vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L12855):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
  ```

  **Реализация C:** [keyboard.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-128)

  Источник: [vterm.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-369) · [Адаптер LMX: ui.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f505fd0f1bb22226).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13219)

  **Форма вызова [`vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13219):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
  ```

  **Реализация C:** [keyboard.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-216)

  Источник: [vterm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-371) · [Адаптер LMX: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_7aa2b2b1cb10b997).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L12923)

  **Форма вызова [`vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L12923):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
  ```

  **Реализация C:** [mouse.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-73)

  Источник: [vterm.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-375) · [Адаптер LMX: ui.lm2:12913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12913)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_efd529beb786bf8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L12908)

  **Форма вызова [`vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L12908):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
  ```

  **Реализация C:** [mouse.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-54)

  Источник: [vterm.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-374) · [Адаптер LMX: ui.lm2:12898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12898)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_3e384bf9a2a1a9ce).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="purpose-cursor"></a>
## Курсор и перемещение

Курсор задаёт текущую позицию; операции движения учитывают размеры строки или экрана.

| Аргументы | Назначение и применение |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move обновляет прямоугольник, добавляя смещения в строках и столбцах. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect перемещает содержимое rect на заданное число строк/столбцов. Moverect переносит сохранённую область, eraserect очищает освободившуюся; оба получают user. |
| `state`, `cursorpos` | Get_cursorpos записывает текущую позицию курсора state в cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12636)

  переместить прямоугольник

  **Форма вызова [`vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12636):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
  ```

  **Реализация в заголовке:** [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-58) · [Адаптер LMX: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12627)

  Источник: [vterm.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-57) · [Адаптер LMX: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12627) · [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-58) · [Адаптер LMX: ui.lm2:12627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12627)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_458aa5ed4a42d0b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12577)

  **Форма вызова [`vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12577):**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
  ```

  **Реализация C:** [vterm.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-305)

  Источник: [vterm.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-621) · [Адаптер LMX: ui.lm2:12561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12561)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fccd963344d5302c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13160)

  **Форма вызова [`vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13160):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
  ```

  <a id="worked-capi_34ca528ffcc31c4e"></a>
  **Пример на LMX · `vterm_state_get_cursorpos`**

  Посчитаем вызовы `vterm_state_get_cursorpos` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\terminal\libvterm\vterm_state_get_cursorpos(state cursorpos)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [state.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2139)

  Источник: [vterm.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-466) · [Адаптер LMX: ui.lm2:13153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13153)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_34ca528ffcc31c4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L11998)

  ------------------------------------------------------------ Интерфейс -------------------------------------------------------------

  **Форма вызова [`ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L11998):**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  **Реализация C:** [isocline.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-153)

  Источник: [isocline.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-149) · [isocline.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-595) · [Адаптер LMX: ui.lm2:11991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11991)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_f93fe91368a8df4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:595 (isocline: ic_async_stop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-595) · [Адаптер LMX: ui.lm2:11991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11991)

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11839)

  Установите стиль символов, начиная с позиции `pos`.

  **Форма вызова [`ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11839):**

  ```lm2
  ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
  ```

  **Реализация C:** [highlight.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-106)

  Источник: [isocline.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-283) · [Адаптер LMX: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828) · [isocline.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9741ce80f92e34e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:284 (isocline: ic_highlight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828)

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11823)

  Экспериментально: Удобная function выделения с помощью bb-кодов. Может быть вызван в callback `ic_highlight_fun_t` для раскрашивания `input` с использованием предоставленного ввода `formatted`, который представляет собой стиль `input` с bb-кодами. Содержимое `formatted` без тегов bbcode должно точно соответствовать `input`.

  **Форма вызова [`ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11823):**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
  ```

  **Реализация C:** [highlight.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-111)

  Источник: [isocline.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811) · [isocline.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d7f50b7bf1ecd77c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:294 (isocline: ic_highlight_formatted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811)

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11257)

  Удобство: начинается ли string `s` с заданного `prefix`, игнорируя регистр (ascii)?

  **Форма вызова [`ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11257):**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
  ```

  **Реализация C:** [common.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-103)

  Источник: [isocline.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-458) · [Адаптер LMX: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249) · [isocline.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-459) · [Адаптер LMX: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_641e05dcd89c8be1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:459 (isocline: ic_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-459) · [Адаптер LMX: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11264)

  Удобство: string `s` начинается с заданного `prefix`?

  **Форма вызова [`ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11264):**

  ```lm2
  ui\terminal\isocline\ic_starts_with(input_s input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------- Сопоставление string
  -------------------------------------------------------------

  </details>

  **Реализация C:** [common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-80)

  Источник: [common.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-76) · [isocline.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-455) · [Адаптер LMX: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_687d1351069a49c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:456 (isocline: ic_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-456) · [Адаптер LMX: ui.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12073)

  Достаточно ли у нас уже завершенных проектов и стоит ли нам возвращаться, если это возможно? (для улучшения задержки)

  **Форма вызова [`ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12073):**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(input_cenv)
  ```

  <a id="worked-capi_5c9430ea973b3a65"></a>
  **Пример на LMX · `ic_stop_completing`**

  Сохраним ответ `ic_stop_completing` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_stop_completing(cenv)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [completions.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-165)

  Источник: [isocline.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-423) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059) · [isocline.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-424) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5c9430ea973b3a65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:424 (isocline: ic_stop_completing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-424) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11245)

  Дублируйте string, используя текущий memory allocator.

  **Форма вызова [`ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11245):**

  ```lm2
  ui\terminal\isocline\ic_strdup(input_s)
  ```

  **Реализация C:** [isocline.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-344)

  Источник: [isocline.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-618) · [Адаптер LMX: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239) · [isocline.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-619) · [Адаптер LMX: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_cbe84f70431e3246).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:619 (isocline: ic_strdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-619) · [Адаптер LMX: ui.lm2:11239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239)

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L11944)

  Установите атрибут текста полужирным шрифтом.

  **Форма вызова [`ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L11944):**

  ```lm2
  ui\terminal\isocline\ic_term_bold(input_enable)
  ```

  **Реализация C:** [isocline.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-420)

  Источник: [isocline.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-548) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_28cc46224cff211a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:549 (isocline: ic_term_bold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12025)

  Вызовите это, когда закончите с function терминала.

  **Форма вызова [`ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12025):**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  **Реализация C:** [isocline.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-365)

  Источник: [isocline.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-524) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-525) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e446d263db9c2f4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:525 (isocline: ic_term_done)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-525) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L11950)

  Установите для атрибута текста курсив.

  **Форма вызова [`ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L11950):**

  ```lm2
  ui\terminal\isocline\ic_term_italic(input_enable)
  ```

  **Реализация C:** [isocline.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-430)

  Источник: [isocline.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-554) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-555) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_29f3f8112c79c04e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:555 (isocline: ic_term_italic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-555) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L11956)

  Установите текстовый атрибут для обратного видео.

  **Форма вызова [`ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L11956):**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(input_enable)
  ```

  **Реализация C:** [isocline.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-435)

  Источник: [isocline.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-557) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-558) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e1e6569a5de43718).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:558 (isocline: ic_term_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-558) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L11962)

  Установите для атрибута текста значение подчеркивания.

  **Форма вызова [`ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L11962):**

  ```lm2
  ui\terminal\isocline\ic_term_underline(input_enable)
  ```

  **Реализация C:** [isocline.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-425)

  Источник: [isocline.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-551) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_726446a333202550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:552 (isocline: ic_term_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13326)

  Удобный макрос для значений по умолчанию из field компоновщика.

  **Форма вызова [`vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13326):**

  ```lm2
  ui\terminal\libvterm\vterm_build(input_builder)
  ```

  **Реализация C:** [vterm.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-51)

  Источник: [vterm.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-48) · [vterm.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-338) · [Адаптер LMX: ui.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13319)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f1bdb717b32b3dfe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13192)

  **Форма вызова [`vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13192):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(input_vt)
  ```

  **Реализация C:** [screen.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1021)

  Источник: [vterm.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-546) · [Адаптер LMX: ui.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13187)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1a9f4034070d4c76).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13201)

  **Форма вызова [`vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13201):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(input_vt)
  ```

  **Реализация C:** [state.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2059)

  Источник: [vterm.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-457) · [Адаптер LMX: ui.lm2:13196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13196)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_d1da4cd62d5f5846).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12363)

  упорядочить точки по порядку потока на экране

  **Форма вызова [`vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12363):**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
  ```

  **Реализация в заголовке:** [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-38) · [Адаптер LMX: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12355)

  Источник: [vterm.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-37) · [Адаптер LMX: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12355) · [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-38) · [Адаптер LMX: ui.lm2:12355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_e5cf20a7d347d0f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12540)

  true, если прямоугольник содержит точку

  **Форма вызова [`vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12540):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
  ```

  **Реализация в заголовке:** [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-51) · [Адаптер LMX: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12532)

  Источник: [vterm.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-50) · [Адаптер LMX: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12532) · [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-51) · [Адаптер LMX: ui.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12532)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_eaa1e66a9ccf2476).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13265)

  **Форма вызова [`vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13265):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(input_state)
  ```

  **Реализация C:** [state.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2239)

  Источник: [vterm.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-474) · [Адаптер LMX: ui.lm2:13261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13261)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_faf312a9966e23c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13270)

  **Форма вызова [`vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13270):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(input_state)
  ```

  **Реализация C:** [state.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2245)

  Источник: [vterm.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-475) · [Адаптер LMX: ui.lm2:13261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13261)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_a14240399b2d9956).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12750)

  **Форма вызова [`vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12750):**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
  ```

  **Реализация C:** [state.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2268)

  Источник: [vterm.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-493) · [Адаптер LMX: ui.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12742)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_28bf56124e7472eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L11863)

  Отключите или включите автоматическое завершение табуляции после завершения, чтобы максимально расширить его, если завершения уникальны. (отключено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L11863):**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(input_enable)
  ```

  **Реализация C:** [isocline.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-225)

  Источник: [isocline.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-350) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8b28f10be45f8b3b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:353 (isocline: ic_enable_auto_tab)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L11870)

  Отключить или включить звук (включено по умолчанию). Звуковой сигнал используется, например, когда вкладка не может найти завершение. Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L11870):**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(input_enable)
  ```

  **Реализация C:** [isocline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-190)

  Источник: [isocline.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-337) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-340) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_80c8c2b51174a179).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:340 (isocline: ic_enable_beep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-340) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L11876)

  Включить автоматическую вставку скобок (включено по умолчанию).

  **Форма вызова [`ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L11876):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
  ```

  **Реализация C:** [isocline.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-300)

  Источник: [isocline.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-395) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-396) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e8b4777b3c3a90ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:396 (isocline: ic_enable_brace_insertion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-396) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L11882)

  Включить подсветку совпадающих фигурных скобок (и выделение несовпадающих фигурных скобок при ошибке).`

  **Форма вызова [`ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L11882):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(input_enable)
  ```

  **Реализация C:** [isocline.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-281)

  Источник: [isocline.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-388) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-389) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_15dd6f79bd8d6688).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:389 (isocline: ic_enable_brace_matching)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-389) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L11894)

  Отключить или включить предварительный просмотр выбора завершения (включено по умолчанию). Возвращает предыдущий параметр.

  **Форма вызова [`ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L11894):**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(input_enable)
  ```

  **Реализация C:** [isocline.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-232)

  Источник: [isocline.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-355) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-357) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_622cbac067f022e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:357 (isocline: ic_enable_completion_preview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-357) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11901)

  Отключите или включите подсветку синтаксиса (включено по умолчанию). Это применяется независимо от того, был ли установлен callback подсветки синтаксиса (`ic_set_highlighter`). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11901):**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(input_enable)
  ```

  **Реализация C:** [isocline.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-267)

  Источник: [isocline.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-377) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-380) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2a95c471382a3a05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:380 (isocline: ic_enable_highlight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-380) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L11908)

  Отключить или включить подсказку (по умолчанию включено). Показывает встроенную подсказку, когда существует одно возможное завершение.

  **Результат:** предыдущую настройку.

  **Форма вызова [`ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L11908):**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(input_enable)
  ```

  <a id="worked-capi_2322d43fc14d4e73"></a>
  **Пример на LMX · `ic_enable_hint`**

  Сохраним ответ `ic_enable_hint` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_enable_hint(enable)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [isocline.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-246)

  Источник: [isocline.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-369) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2322d43fc14d4e73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:372 (isocline: ic_enable_hint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L11922)

  Отключить или включить отображение коротких справочных сообщений для поиска по истории и т. д. (полная справка всегда отображается при нажатии F1, независимо от этой настройки)

  **Результат:** предыдущую настройку.

  **Форма вызова [`ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L11922):**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(input_enable)
  ```

  **Реализация C:** [isocline.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-274)

  Источник: [isocline.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-364) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-367) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_dfc58e9acc2bffe6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:367 (isocline: ic_enable_inline_help)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-367) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L11928)

  Отключите или включите многострочный ввод (включено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L11928):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(input_enable)
  ```

  **Реализация C:** [isocline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-183)

  Источник: [isocline.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-333) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-335) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_422d348f9b1d291d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:335 (isocline: ic_enable_multiline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-335) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L11935)

  Отключите или включите автоматическое определение строк продолжения при многострочном вводе, чтобы оно соответствовало первоначальному запросу. Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L11935):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
  ```

  **Реализация C:** [isocline.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-239)

  Источник: [isocline.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-359) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-362) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_98333dcc06c73619).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:362 (isocline: ic_enable_multiline_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-362) · [Адаптер LMX: ui.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11647)

  Установите обработчик завершения по умолчанию.

  **Форма вызова [`ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11647):**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
  ```

  **Реализация C:** [completions.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-291)

  Источник: [isocline.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-167) · [Адаптер LMX: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639) · [isocline.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3393fa33dc42a126).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:172 (isocline: ic_set_default_completer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639)

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L11851)

  Установите подсветку синтаксиса. Может быть только одна function выделения, повторная установка которой отключает предыдущую.

  **Форма вызова [`ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L11851):**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
  ```

  **Реализация C:** [isocline.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-327)

  Источник: [isocline.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844) · [isocline.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8d62eb5031ab95ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:281 (isocline: ic_set_default_highlighter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844)

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11185)

  Установите соответствующие пары скобок для автоматической вставки. Передайте `NULL` для `()[]{}\"\"''` по умолчанию.

  **Форма вызова [`ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11185):**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
  ```

  **Реализация C:** [isocline.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-307)

  Источник: [isocline.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-398) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180) · [isocline.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-400) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a50a297a2d4013fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:400 (isocline: ic_set_insertion_braces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-400) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11191)

  Установите соответствующие пары скобок. Передайте `NULL` для `"()[]{}"` по умолчанию.

  **Форма вызова [`ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11191):**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
  ```

  **Реализация C:** [isocline.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-288)

  Источник: [isocline.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-391) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180) · [isocline.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-393) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_80a212c5dc28c113).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:393 (isocline: ic_set_matching_braces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-393) · [Адаптер LMX: ui.lm2:11180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11219)

  **Форма вызова [`ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11219):**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
  ```

  **Реализация C:** [isocline.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-178)

  Источник: [isocline.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-325) · [Адаптер LMX: ui.lm2:11213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11213)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d8d999215646486a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:325 (isocline: ic_set_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-325) · [Адаптер LMX: ui.lm2:11213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11213)

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11415)

  Установите задержку в миллисекундах для чтения escape-последовательностей, чтобы отличить одиночный ESC от начала escape-последовательности. По умолчанию установлено значение 100 мс и 10 мс, но оно может быть увеличено при работе с очень медленными терминалами.

  **Форма вызова [`ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11415):**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
  ```

  **Реализация C:** [isocline.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-260)

  Источник: [isocline.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-383) · [Адаптер LMX: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406) · [isocline.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-386) · [Адаптер LMX: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_6c5fcf7acf42bfcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:386 (isocline: ic_set_tty_esc_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-386) · [Адаптер LMX: ui.lm2:11406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406)

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12978)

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

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12978):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
  ```

  **Реализация C:** [parser.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-388)

  Источник: [vterm.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-415) · [Адаптер LMX: ui.lm2:12969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12969) · [vterm-dump.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_73924eec648e5832).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L12936)

  Обычно NUL, can, SUB и DEL игнорируются. Установка этого значения true приводит к тому, что они будут генерироваться callback 'control'.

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

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L12936):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
  ```

  **Реализация C:** [parser.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-399)

  Источник: [vterm.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-418) · [Адаптер LMX: ui.lm2:12928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12928) · [vterm.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-421) · [Адаптер LMX: ui.lm2:12928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12928)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_4452c67a1ff86acb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12659)

  Псевдоним обратной совместимости на короткое время, когда он был в 0.3-RC1.

  **Форма вызова [`vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12659):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
  ```

  **Реализация C:** [screen.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1043)

  Источник: [vterm.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-556) · [Адаптер LMX: ui.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12652) · [vterm.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-559) · [Адаптер LMX: ui.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12652)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_05c683806eaffc60).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12680)

  **Форма вызова [`vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12680):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
  ```

  **Реализация C:** [screen.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1032)

  Источник: [vterm.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-554) · [Адаптер LMX: ui.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12674)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_ed1341e7a5f773e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12708)

  **Форма вызова [`vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12708):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
  ```

  **Реализация C:** [screen.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1053)

  Источник: [vterm.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-548) · [Адаптер LMX: ui.lm2:12699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12699)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f0098d09cae5d12a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12647)

  **Форма вызова [`vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12647):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
  ```

  **Реализация C:** [screen.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1091)

  Источник: [vterm.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-571) · [Адаптер LMX: ui.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12641)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_aee53d16e0045d42).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12722)

  **Форма вызова [`vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12722):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
  ```

  **Реализация C:** [screen.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1064)

  Источник: [vterm.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-551) · [Адаптер LMX: ui.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12713)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_886cfa9f8a24aec6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12761)

  **Форма вызова [`vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12761):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
  ```

  **Реализация C:** [pen.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-271)

  Источник: [vterm.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-471) · [Адаптер LMX: ui.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12755)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_11e3f68f71657fea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12828)

  **Форма вызова [`vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12828):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
  ```

  **Реализация C:** [state.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2144)

  Источник: [vterm.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-459) · [Адаптер LMX: ui.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12819)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_63fc385ca2cbf368).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12814)

  **Форма вызова [`vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12814):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
  ```

  **Реализация C:** [state.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2256)

  Источник: [vterm.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-490) · [Адаптер LMX: ui.lm2:12802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12802)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_da1727c93f89e1a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12737)

  **Форма вызова [`vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12737):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
  ```

  **Реализация C:** [state.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2181)

  Источник: [vterm.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-473) · [Адаптер LMX: ui.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12727)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_8c3ccc8ff2f4f1e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12842)

  **Форма вызова [`vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12842):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
  ```

  **Реализация C:** [state.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2164)

  Источник: [vterm.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-462) · [Адаптер LMX: ui.lm2:12833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12833)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_ea995af0b7f35903).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

P — память, выделенная isocline, для ic_free. Vt — терминал VTerm для vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12054)

  Освободите потенциально пользовательский pointer выделения (в частности, результат, возвращаемый из `ic_readline`)

  **Форма вызова [`ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12054):**

  ```lm2
  ui\terminal\isocline\ic_free(input_p)
  ```

  <a id="worked-capi_687bed36b02f2175"></a>
  **Пример на LMX · `ic_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui\terminal\isocline\ic_free(p)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ic_free`.

  **Реализация C:** [isocline.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-334)

  Источник: [isocline.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-612) · [Адаптер LMX: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049) · [isocline.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-613) · [Адаптер LMX: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_687bed36b02f2175).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:613 (isocline: ic_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-613) · [Адаптер LMX: ui.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049)

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13209)

  **Фрагмент исходного примера:**

  ```c
    }

    printf("\n");

    close(fd);
    vterm_free(vt);

    return 0;
  }
  ```

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13209):**

  ```lm2
  ui\terminal\libvterm\vterm_free(input_vt)
  ```

  **Реализация C:** [vterm.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-84)

  Источник: [vterm.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-345) · [Адаптер LMX: ui.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13205) · [vterm-dump.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibvterm%2Fbin%2Fvterm-dump.c&lang=ru#line-242)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_07121186a227ba91).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11972)

  Получите текущий маркер приглашения продолжения.

  **Форма вызова [`ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11972):**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  **Реализация C:** [isocline.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-173)

  Источник: [isocline.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-330) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966) · [isocline.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-331) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5f0f01bf97f0d71a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:331 (isocline: ic_get_continuation_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-331) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11978)

  Получите текущий маркер подсказки.

  **Форма вызова [`ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11978):**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  **Реализация C:** [isocline.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-168)

  Источник: [isocline.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-327) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966) · [isocline.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-328) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2b0d81eabe873216).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:328 (isocline: ic_get_prompt_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-328) · [Адаптер LMX: ui.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12066)

  Есть ли у нас уже какие-то доработки?

  **Форма вызова [`ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12066):**

  ```lm2
  ui\terminal\isocline\ic_has_completions(input_cenv)
  ```

  <a id="worked-capi_997c2493e3e5d4c7"></a>
  **Пример на LMX · `ic_has_completions`**

  Сохраним ответ `ic_has_completions` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\terminal\isocline\ic_has_completions(cenv)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [completions.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-161)

  Источник: [isocline.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-420) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059) · [isocline.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-421) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_997c2493e3e5d4c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:421 (isocline: ic_has_completions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-421) · [Адаптер LMX: ui.lm2:12059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12515)

  **Форма вызова [`vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12515):**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(input_major input_minor)
  ```

  **Реализация C:** [vterm.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-415)

  Источник: [vterm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-323) · [Адаптер LMX: ui.lm2:12509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12509)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f67aa59dbb9b9df8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12384)

  **Форма вызова [`vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12384):**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(input_prop)
  ```

  **Реализация C:** [vterm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-287)

  Источник: [vterm.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-619) · [Адаптер LMX: ui.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12378)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_30fadd04f31dc713).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13173)

  **Форма вызова [`vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13173):**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
  ```

  **Реализация C:** [vterm.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-108)

  Источник: [vterm.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-347) · [Адаптер LMX: ui.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13165)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_04ecb73768a778a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13183)

  **Форма вызова [`vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13183):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
  ```

  **Реализация C:** [parser.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-394)

  Источник: [vterm.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-416) · [Адаптер LMX: ui.lm2:13178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b56507befabaa18b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13229)

  **Форма вызова [`vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13229):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
  ```

  **Реализация C:** [screen.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1059)

  Источник: [vterm.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13224)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_c0e2b2ac90c6fc92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13234)

  **Форма вызова [`vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13234):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
  ```

  **Реализация C:** [screen.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1069)

  Источник: [vterm.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13224)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_cd6e95f0fd7d1944).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13003)

  **Форма вызова [`vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13003):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
  ```

  **Реализация C:** [screen.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1009)

  Источник: [vterm.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-600) · [Адаптер LMX: ui.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12996)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1efba1fdf20de5cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L12893)

  **Форма вызова [`vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L12893):**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
  ```

  **Реализация C:** [vterm.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-116)

  Источник: [vterm.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:12885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12885)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b7a6ef968218c237).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13252)

  **Форма вызова [`vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13252):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
  ```

  **Реализация C:** [state.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2159)

  Источник: [vterm.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-460) · [Адаптер LMX: ui.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13247)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_c137b70e854df2ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13107)

  **Форма вызова [`vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13107):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
  ```

  **Реализация C:** [state.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2251)

  Источник: [vterm.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-476) · [Адаптер LMX: ui.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13099)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fb542d4f37658ab1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13257)

  **Форма вызова [`vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13257):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
  ```

  **Реализация C:** [state.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2176)

  Источник: [vterm.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-463) · [Адаптер LMX: ui.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13247)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_c4a6ca7ba3adeca6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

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

  Инициализируйте с помощью пользовательских function распределения. Эту function следует вызывать как первую function в программе!

  **Форма вызова `ic_init_custom_alloc`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [isocline.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-608) · [Описание LMX: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90) · [isocline.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-610) · [Описание LMX: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_657f2b3320c8eced).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:610 (isocline: ic_init_custom_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-610) · [Описание LMX: text_hash_extra_isocline.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90)

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12095)

  Выделить с помощью текущего memory allocator.

  **Форма вызова [`ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12095):**

  ```lm2
  ui\terminal\isocline\ic_malloc(input_sz)
  ```

  <a id="worked-capi_5e2f6139bac65a1b"></a>
  **Пример на LMX · `ic_malloc`**

  Сохраним адрес, возвращённый `ic_malloc`, и проверим его перед обращением к данным.

  ```lm2
  @: address := ui\terminal\isocline\ic_malloc(sz)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [isocline.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-339)

  Источник: [isocline.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-615) · [Адаптер LMX: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089) · [isocline.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-616) · [Адаптер LMX: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5e2f6139bac65a1b).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:616 (isocline: ic_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-616) · [Адаптер LMX: ui.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089)

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12038)

  ------------------------------------------------------------ Терминал -------------------------------------------------------------

  **Форма вызова [`ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12038):**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  **Реализация C:** [isocline.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-359)

  Источник: [isocline.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-355) · [isocline.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-522) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3957c08faa95c2f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:522 (isocline: ic_term_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-522) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12044)

  Сбросьте атрибуты текста.

  **Форма вызова [`ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12044):**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  **Реализация C:** [isocline.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-402)

  Источник: [isocline.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-568) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-569) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_fd31b148a34a0d13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:569 (isocline: ic_term_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-569) · [Адаптер LMX: ui.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12527)

  Удобный ярлык для случаев по умолчанию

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

  Передайте текст с управляющими последовательностями из файла или через стандартный ввод. Лицензия примера — MIT.

  **Форма вызова [`vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12527):**

  ```lm2
  ui\terminal\libvterm\vterm_new(input_rows input_cols)
  ```

  **Реализация C:** [vterm.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-30)

  Источник: [vterm.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-340) · [Адаптер LMX: ui.lm2:12519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12519) · [vterm.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-341) · [Адаптер LMX: ui.lm2:12519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12519)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_89640449f9e1bbb3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

  <a id="scenario-more_systems_terminal_cursor"></a>
  **Применить возврат каретки к экрану терминала**

  Передадим виртуальному терминалу «abc», возврат каретки и «X». Возврат каретки переводит курсор в начало текущей строки.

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

  На экране остаётся «Xbc», а курсор стоит в столбце 1. Экран хранится в памяти и не требует настоящего терминального окна.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_terminal_cursor.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_terminal_cursor.lm3&lang=ru&ref=main#line-1)

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12594)

  Эти ярлыки обычно не рекомендуются в пользу простого использования vterm_build().

  **Форма вызова [`vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12594):**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
  ```

  **Реализация C:** [vterm.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-38)

  Источник: [vterm.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-342) · [Адаптер LMX: ui.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12582) · [vterm.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-343) · [Адаптер LMX: ui.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12582)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_492ac9a7dec72247).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12669)

  **Форма вызова [`vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12669):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
  ```

  **Реализация C:** [screen.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-902)

  Источник: [vterm.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-573) · [Адаптер LMX: ui.lm2:12663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12663)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_5ce61d39f0b6a75b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12771)

  **Форма вызова [`vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12771):**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
  ```

  **Реализация C:** [state.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2072)

  Источник: [vterm.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-465) · [Адаптер LMX: ui.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12765)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_19941ef2b7805c22).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

[Все группы операторов](../operators.ru.md)
