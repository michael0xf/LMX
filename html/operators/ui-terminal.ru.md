# Терминал

Терминал — библиотеки Isocline и libvterm.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\terminal`.

Терминал объединяет поток байтов, экранные ячейки и события клавиатуры. Редактор строки добавляет историю и completion; эмулятор терминала разбирает входной поток и сообщает об изменениях экрана через callback.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libvterm | [Справка](../../docs/core_catalog/bindings/systems_libvterm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12373) | Парсер виртуального терминала обрабатывает байтовые последовательности без реального окна терминала. |
| Isocline | [Справка](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L11334) | Интерактивное редактирование строк и компактные предикаты символов для дополнения и синтаксической классификации. |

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

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11827)

  В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. (string завершения копируется по изоклине, ее не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion`](../../docs/core_catalog/bindings/ui.lm2#L11827):**

  ```lm2
  ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-274)

  Источник: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_21b85d747195a51c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_add_completion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11867)

  В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. `display` используется для отображения завершения в меню завершения, а `help` отображается, например, для подсказок. По умолчанию оба могут быть `NULL`. (все копируются по изоклине и их не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion_ex`](../../docs/core_catalog/bindings/ui.lm2#L11867):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-278)

  Источник: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_786036d83e0e4089).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_add_completion_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11891)

  Примитивное завершение, не может использоваться с большинством трансформаторов (таких как `ic_complete_word` и `ic_complete_qword`). По завершении `delete_before` _bytes_  удаляется перед позицией курсора, `delete_after` _bytes_  удаляется после курсора и, наконец, `completion` вставляется. `display` используется для отображения завершения в меню завершения, а `help` отображается с подсказкой. И `display`, и `help` могут быть NULL. (все копируются по изоклине и их не нужно сохранять или выделять).

  **Форма вызова [`ic_add_completion_prim`](../../docs/core_catalog/bindings/ui.lm2#L11891):**

  ```lm2
  ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-282)

  Источник: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9e8bb2abb1549007).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_add_completion_prim](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11908)

  В callback завершения (обычно из ic_complete_word()) используйте эту function для добавления дополнений. array `completions` должен завершаться элементом NULL, и все элементы добавляются как дополнения, если они начинаются с `prefix`.

  **Форма вызова [`ic_add_completions`](../../docs/core_catalog/bindings/ui.lm2#L11908):**

  ```lm2
  ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-265)

  Источник: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_74fe044a4c08fee3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_add_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)

- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11848)

  Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым ("."). Если `extensions` — это NULL, любое расширение будет соответствовать. Каждый корневой каталог должен заканчиваться разделителем каталогов _not_. Если каталог завершен, в конец добавляется `dir_separator`, если это не `0`. Обычно `dir_separator` — это `/`, но в системах Windows его можно установить на `\\`. Например: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (здесь уже используется ic_complete_quoted_word(), поэтому не вызывайте его из обработчика слов).

  **Форма вызова [`ic_complete_filename`](../../docs/core_catalog/bindings/ui.lm2#L11848):**

  ```lm2
  ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completers.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-673)

  Источник: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5905a580de9b7c96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_complete_filename](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11949)

  Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются. Например, завершая `hello world`, `fun` всегда просто завершает `hel` или `hello w` до `hello world`, но в зависимости от ввода пользователя он будет завершен как: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` с соответствующими кавычками и escape-символами. Если `is_word_char` — NULL, используется `&ic_char_is_nonseparator` по умолчанию.

  **Форма вызова [`ic_complete_qword`](../../docs/core_catalog/bindings/ui.lm2#L11949):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completers.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-126)

  Источник: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5c5092158630d737).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_complete_qword](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11931)

  Заполните _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `is_word_char` — это набор символов, которые являются частью "word". Используйте NULL по умолчанию (`&ic_char_is_nonseparator`). `escape_char` — это escape-символ, обычно `\`, но используйте 0, чтобы не было escape-символов. `quote_chars` определяет котировки, используйте NULL для котировок `"\'\""` по умолчанию.

  **Форма вызова [`ic_complete_qword_ex`](../../docs/core_catalog/bindings/ui.lm2#L11931):**

  ```lm2
  ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_348e806bef8cd59e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_complete_qword_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11961)

  Заполните _word_ (т. е. _token_). Вызывает предоставленную пользователем function `fun` для завершения на текущем _word_. Эту function должны использовать почти все средства завершения, предоставленные пользователем. Если `is_word_char` — NULL, используется значение по умолчанию `&ic_char_is_nonseparator`. `prefix`, переданный в `fun`, модифицируется так, чтобы содержать только текущее слово, а любые результаты из `ic_add_completion` автоматически корректируются для замены этой части. Например, при вводе "hello w" пользователь `fun` получает только `w` и может просто завершить "world", в результате чего получится "hello world" без необходимости учитывать `delete_before` и т. д.

  **Форма вызова [`ic_complete_word`](../../docs/core_catalog/bindings/ui.lm2#L11961):**

  ```lm2
  ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-40)

  Источник: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_1d78493910db1d65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_complete_word](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12235)

  Получите argument завершения, переданный в `ic_set_completer`.

  **Форма вызова [`ic_completion_arg`](../../docs/core_catalog/bindings/ui.lm2#L12235):**

  ```lm2
  ui\terminal\isocline\ic_completion_arg(input_cenv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-157)

  Источник: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_629408f068cd8c4f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_completion_arg](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2ba5b3b835203e44)

  **Форма вызова `ic_completion_input`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2ba5b3b835203e44).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_completion_input](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11357)

  Добавить запись в историю

  **Форма вызова [`ic_history_add`](../../docs/core_catalog/bindings/ui.lm2#L11357):**

  ```lm2
  ui\terminal\isocline\ic_history_add(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-215)

  Источник: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_500d39e44a73e125).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_history_add](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12160)

  Очистите историю.

  **Форма вызова [`ic_history_clear`](../../docs/core_catalog/bindings/ui.lm2#L12160):**

  ```lm2
  ui\terminal\isocline\ic_history_clear()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-220)

  Источник: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_abff5f08250e384c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_history_clear](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12167)

  Удалить последнюю запись в истории. Последний возвращенный ввод из ic_readline() автоматически добавляется в историю; эта function удаляет его.

  **Форма вызова [`ic_history_remove_last`](../../docs/core_catalog/bindings/ui.lm2#L12167):**

  ```lm2
  ui\terminal\isocline\ic_history_remove_last()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-210)

  Источник: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_7421b425a9a54bdf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_history_remove_last](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11735)

  Удобство: совпадают ли какие-либо из указанных token? Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0. а `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 4.

  **Форма вызова [`ic_match_any_token`](../../docs/core_catalog/bindings/ui.lm2#L11735):**

  ```lm2
  ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1045)

  Источник: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_6ec3857fc0d04bd9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_match_any_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)

- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11392)

  Прочитайте вводимые пользователем данные, используя широкие возможности редактирования.

  **Результат:** в heap выделяются входные данные в случае успеха, которые вызывающей стороной должны быть `free`d.
  Возвращает NULL в случае ошибки или если пользователь нажал ctrl+d или ctrl+c.

  Если стандартный ввод (`stdin`) не имеет возможности редактирования (например, тупой терминал (например, `TERM`=`dumb`), , работающий в отладочной программе, канале или перенаправленном файле и т. д.), ввод считывается непосредственно из input stream до следующей строки без возможности редактирования.
  См. также `ic_set_prompt_marker`(), `ic_style_def`().

  **Форма вызова [`ic_readline`](../../docs/core_catalog/bindings/ui.lm2#L11392):**

  ```lm2
  ui\terminal\isocline\ic_readline(input_prompt_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-58)

  Источник: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_209ce23533dedb8d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_readline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11755)

  ------------------------------------------------------------ Линия чтения с временным заполнителем и маркером -------------------------------------------------------------

  **Форма вызова [`ic_readline_ex`](../../docs/core_catalog/bindings/ui.lm2#L11755):**

  ```lm2
  ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-459)

  Источник: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3452f8f3be11817e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_readline_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Разрешает сохранять повторяющиеся строки истории. |
| `fname`, `max_entries` | Файл истории и предел записей; fname = NULL отключает сохранение на диск, max_entries = -1 выбирает стандартный предел. |
| `delay_ms` | Задержка перед показом подсказки в миллисекундах. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L12068)

  Отключить или включить дублирование записей в истории (по умолчанию отключено). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_history_duplicates`](../../docs/core_catalog/bindings/ui.lm2#L12068):**

  ```lm2
  ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-200)

  Источник: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a2e86ada4ec39d1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_history_duplicates](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11569)

  Установите задержку в миллисекундах перед отображением подсказки. Может быть нулевым. (500 мс по умолчанию).

  **Форма вызова [`ic_set_hint_delay`](../../docs/core_catalog/bindings/ui.lm2#L11569):**

  ```lm2
  ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-253)

  Источник: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_92c9323cfd89adde).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_hint_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11592)

  **Форма вызова [`ic_set_history`](../../docs/core_catalog/bindings/ui.lm2#L11592):**

  ```lm2
  ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-205)

  Источник: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_614d49baf463b821).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_history](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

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

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L12042)

  Отключите или включите цветной вывод (включено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_color`](../../docs/core_catalog/bindings/ui.lm2#L12042):**

  ```lm2
  ui\terminal\isocline\ic_enable_color(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-195)

  Источник: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_24d07236d0cdd56d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_color](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12901)

  Аналогично vterm_state_set_default_colors(), но также сбрасывает цвета в экранном buffer(ах).

  **Форма вызова [`vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L12901):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1172)

  Источник: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_2cffd7d8c381b9e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13001)

  **Форма вызова [`vterm_state_set_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13001):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-242)

  Источник: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_6d26dc0bcdfb03b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12988)

  **Форма вызова [`vterm_state_set_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L12988):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-257)

  Источник: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_487c619a32b5f535).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Закрывает область стиля, открытую ic_style_open, и восстанавливает предшествующий стиль.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12173)

  Покончить с глобальным стилем.

  **Форма вызова [`ic_style_close`](../../docs/core_catalog/bindings/ui.lm2#L12173):**

  ```lm2
  ui\terminal\isocline\ic_style_close()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-143)

  Источник: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_38e0ba10921e93bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_style_close](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def связывает имя с описанием стиля; style_open применяет описание к области вывода, term_style — к последующему терминальному выводу. |
| `foreground`, `color` | Foreground выбирает текст или фон; color — индекс ANSI либо RGB-число 0xRRGGBB в соответствующей функции. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb записывает VTermColor в col из индекса idx либо входных RGB-компонентов 0…255. |
| `screen`, `state` | Convert_color_to_rgb использует палитру этого screen/state и заменяет переданный col его RGB-значением. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11459)

  Определите или переопределите стиль.

  **Форма вызова [`ic_style_def`](../../docs/core_catalog/bindings/ui.lm2#L11459):**

  ```lm2
  ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-133)

  Источник: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5f3f2441b053e3a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_style_def](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11366)

  Запустите глобальный стиль, который сбрасывается только при вызове соответствующего ic_style_close().

  **Форма вызова [`ic_style_open`](../../docs/core_catalog/bindings/ui.lm2#L11366):**

  ```lm2
  ui\terminal\isocline\ic_style_open(input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-138)

  Источник: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_b111cd99f579832a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_style_open](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11787)

  Установите для атрибута текста index цветовой палитры ansi между 0 и 255 (или 256 для цвета ANSI "default" ). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

  **Форма вызова [`ic_term_color_ansi`](../../docs/core_catalog/bindings/ui.lm2#L11787):**

  ```lm2
  ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-440)

  Источник: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3006fe08e240fc02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_color_ansi](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11800)

  Установите текстовый атрибут на цвет 24-bit RGB (между `0x000000` и `0xFFFFFF`). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

  **Форма вызова [`ic_term_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L11800):**

  ```lm2
  ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-447)

  Источник: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e466eb5c034acf7b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_color_rgb](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11468)

  Установите атрибуты текста из стиля.

  **Форма вызова [`ic_term_style`](../../docs/core_catalog/bindings/ui.lm2#L11468):**

  ```lm2
  ui\terminal\isocline\ic_term_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-408)

  Источник: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9f547aee30db0611).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_style](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12813)

  Создайте новый instance VTermColor, представляющий индексированный цвет с заданным index.

  **Форма вызова [`vterm_color_indexed`](../../docs/core_catalog/bindings/ui.lm2#L12813):**

  ```lm2
  ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [vterm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-199)

  Источник: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_be609c042b02976e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12829)

  Создает новый instance VTermColor, представляющий заданные значения RGB.

  **Форма вызова [`vterm_color_rgb`](../../docs/core_catalog/bindings/ui.lm2#L12829):**

  ```lm2
  ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [vterm.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-186)

  Источник: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_83ea1f683507bbe2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13231)

  То же, что vterm_state_convert_color_to_rgb(), но вместо instance `state` принимает instance `screen`.

  **Форма вызова [`vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13231):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1155)

  Источник: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_045d2378cdbcc563).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13332)

  Проверяет, что данный цвет `col` действительно является цветом RGB. После завершения этой function VTERM_COLOR_IS_RGB(col) вернет true, а все остальные flag, хранящиеся в `col->type`, будут сброшены.

  **Форма вызова [`vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/ui.lm2#L13332):**

  ```lm2
  ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-263)

  Источник: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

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

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L12142)

  Получите палитру, используемую терминалом: обычно она инициализируется из переменной среды COLORTERM. Возможные значения COLORTERM для каждой палитры указаны в скобках.

  **Форма вызова [`ic_term_get_color_bits`](../../docs/core_catalog/bindings/ui.lm2#L12142):**

  ```lm2
  ui\terminal\isocline\ic_term_get_color_bits()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-414)

  Источник: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_fbf6ed1ab4f53088).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_get_color_bits](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13510)

  Сравнивает два цвета. Возвращает true, если цвета равны, и false в противном случае.

  **Форма вызова [`vterm_color_is_equal`](../../docs/core_catalog/bindings/ui.lm2#L13510):**

  ```lm2
  ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-211)

  Источник: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_227a9c57f3389ea0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12421)

  **Форма вызова [`vterm_get_attr_type`](../../docs/core_catalog/bindings/ui.lm2#L12421):**

  ```lm2
  ui\terminal\libvterm\vterm_get_attr_type(input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-266)

  Источник: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f01f95274566fd96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13247)

  **Форма вызова [`vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/ui.lm2#L13247):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1127)

  Источник: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_683b0a4f8e541da8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13345)

  **Форма вызова [`vterm_state_get_default_colors`](../../docs/core_catalog/bindings/ui.lm2#L13345):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-231)

  Источник: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_3e04f86b8912a23e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13319)

  **Форма вызова [`vterm_state_get_palette_color`](../../docs/core_catalog/bindings/ui.lm2#L13319):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-237)

  Источник: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_bf437423a05bbe50).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13294)

  **Форма вызова [`vterm_state_get_penattr`](../../docs/core_catalog/bindings/ui.lm2#L13294):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-551)

  Источник: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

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

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11604)

  Удобство: class символов для цифр (`[0-9]`).

  **Форма вызова [`ic_char_is_digit`](../../docs/core_catalog/bindings/ui.lm2#L11604):**

  ```lm2
  ui\terminal\isocline\ic_char_is_digit(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-977)

  Источник: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_431c8368cb0a34c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_digit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)

- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11611)

  Удобство: class символов для букв имени файла (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

  **Форма вызова [`ic_char_is_filename_letter`](../../docs/core_catalog/bindings/ui.lm2#L11611):**

  ```lm2
  ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1005)

  Источник: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_4f68658d91d0157b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_filename_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)

- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11618)

  Удобство: class символов для шестнадцатеричных цифр (`[A-Fa-f0-9]`).

  **Форма вызова [`ic_char_is_hexdigit`](../../docs/core_catalog/bindings/ui.lm2#L11618):**

  ```lm2
  ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-984)

  Источник: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_383867abf4cdf41d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_hexdigit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)

- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11625)

  Удобство: class символов для букв-идентификаторов (`[A-Za-z0-9_-]` и любой юникод > 0x80).

  **Форма вызова [`ic_char_is_idletter`](../../docs/core_catalog/bindings/ui.lm2#L11625):**

  ```lm2
  ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-998)

  Источник: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_10c607ac1a8c31d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_idletter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)

- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11632)

  Удобство: class символов для букв (`[A-Za-z]` и любой юникод >0x80).

  **Форма вызова [`ic_char_is_letter`](../../docs/core_catalog/bindings/ui.lm2#L11632):**

  ```lm2
  ui\terminal\isocline\ic_char_is_letter(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-991)

  Источник: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_b92b4ce8654985ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)

- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11639)

  Удобство: class символов для неразделителей.

  **Форма вызова [`ic_char_is_nonseparator`](../../docs/core_catalog/bindings/ui.lm2#L11639):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-971)

  Источник: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e821a131fb52d595).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_nonseparator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)

- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11646)

  Удобство: class символов для непробельных `[^ \t\r\n]`.

  **Форма вызова [`ic_char_is_nonwhite`](../../docs/core_catalog/bindings/ui.lm2#L11646):**

  ```lm2
  ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-959)

  Источник: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_179df7be17a1b099).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_nonwhite](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)

- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11654)

  Удобство: class символов для разделителей. (``[ \t\r\n,.;:/\\(){}\[\]]``.) Используется для границ слов на изоклине.

  **Форма вызова [`ic_char_is_separator`](../../docs/core_catalog/bindings/ui.lm2#L11654):**

  ```lm2
  ui\terminal\isocline\ic_char_is_separator(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-964)

  Источник: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d86adefe37be8572).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_separator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)

- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11661)

  Удобство: class символов для пробелов `[ \t\r\n]`.

  **Форма вызова [`ic_char_is_white`](../../docs/core_catalog/bindings/ui.lm2#L11661):**

  ```lm2
  ui\terminal\isocline\ic_char_is_white(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-952)

  Источник: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d8ef1e0e6a226db6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_char_is_white](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)

- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11697)

  Удобство: если это начало token, верните длину. В противном случае верните 0.

  **Форма вызова [`ic_is_token`](../../docs/core_catalog/bindings/ui.lm2#L11697):**

  ```lm2
  ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1012)

  Источник: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_bfb5c7eccd0dffdb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_is_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)

- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13476)

  **Форма вызова [`vterm_get_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13476):**

  ```lm2
  ui\terminal\libvterm\vterm_get_utf8(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-128)

  Источник: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_a997d3a3397f5c92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13280)

  Ни одна из этих function NUL-завершает buffer

  **Форма вызова [`vterm_screen_get_chars`](../../docs/core_catalog/bindings/ui.lm2#L13280):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-960)

  Источник: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_7fa46852b5b4ab83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13263)

  **Форма вызова [`vterm_screen_get_text`](../../docs/core_catalog/bindings/ui.lm2#L13263):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-965)

  Источник: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b3d6ef158424b050).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_431c8368cb0a34c1"></a>
#### Шаблон вызова: `ui\terminal\ic_char_is_digit`

Распознавание однобайтового символа 7 как ASCII-цифры.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: s
        long: len
        return: native_bool
        run:
            return: ui\terminal\ic_char_is_digit(s len)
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

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L53) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lm2#L67)

Статус исполнения проверок: `NOT_RUN`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `pos` | Входной UTF-8 текст и позиция в байтах. Next/prev_char возвращает позицию в байтах следующей/предыдущей кодовой точки. |
| `is_token_char`, `token` | Match_token проверяет совпадение с token, учитывая границы, заданные is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar отправляет терминалу введённую кодовую точку c с маской модификаторов mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11716)

  Удобство: соответствует ли это указанному token? Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0. а `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` возвращает 3.

  **Форма вызова [`ic_match_token`](../../docs/core_catalog/bindings/ui.lm2#L11716):**

  ```lm2
  ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1030)

  Источник: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d6fdec3a5dc59fb4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_match_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)

- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11674)

  Удобство: возвращает позицию следующей code point в string UTF-8  `s` из позиции `pos`. Возвращает `-1`, если `pos < 0` или `pos >= strlen(s)` (или другие ошибки).

  **Форма вызова [`ic_next_char`](../../docs/core_catalog/bindings/ui.lm2#L11674):**

  ```lm2
  ui\terminal\isocline\ic_next_char(input_s input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-926)

  Источник: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9281e5076b28b044).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_next_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11682)

  ------------------------------------------------------------- Строковые помощники -------------------------------------------------------------

  **Форма вызова [`ic_prev_char`](../../docs/core_catalog/bindings/ui.lm2#L11682):**

  ```lm2
  ui\terminal\isocline\ic_prev_char(input_s input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stringbuf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-918)

  Источник: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_7bf81d9788fd6f6e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_prev_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L13192)

  **Форма вызова [`vterm_keyboard_unichar`](../../docs/core_catalog/bindings/ui.lm2#L13192):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keyboard.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-7)

  Источник: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_8ba2589fb922ce4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Vt выбирает терминал; is_utf8 включает или выключает UTF-8 при разборе входящего текста.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13082)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_set_utf8`](../../docs/core_catalog/bindings/ui.lm2#L13082):**

  ```lm2
  ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-133)

  Источник: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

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

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11429)

  **Форма вызова [`ic_print`](../../docs/core_catalog/bindings/ui.lm2#L11429):**

  ```lm2
  ui\terminal\isocline\ic_print(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-123)

  Источник: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9da3a00da448844b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_print](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_2e76b63a2d3af3e1)

  Печать в формате с разметкой bbcode.

  **Форма вызова `ic_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [isocline.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-111)

  Источник: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2e76b63a2d3af3e1).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_printf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11435)

  Печать с разметкой bbcode, заканчивающейся новой строкой.

  **Форма вызова [`ic_println`](../../docs/core_catalog/bindings/ui.lm2#L11435):**

  ```lm2
  ui\terminal\isocline\ic_println(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-128)

  Источник: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8622c71372dcb45a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_println](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12185)

  Промойте выход терминала. (также происходит автоматически с символами новой строки ('\n')).

  **Форма вызова [`ic_term_flush`](../../docs/core_catalog/bindings/ui.lm2#L12185):**

  ```lm2
  ui\terminal\isocline\ic_term_flush()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-371)

  Источник: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a173d8b3151bc214).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_flush](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11767)

  Запишите форматированную string в консоль.

  **Форма вызова [`ic_term_vwritef`](../../docs/core_catalog/bindings/ui.lm2#L11767):**

  ```lm2
  ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-396)

  Источник: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_642ef950c2bf7970).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_vwritef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11441)

  Запишите string в консоль (и обработайте escape-последовательности CSI).

  **Форма вызова [`ic_term_write`](../../docs/core_catalog/bindings/ui.lm2#L11441):**

  ```lm2
  ui\terminal\isocline\ic_term_write(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-377)

  Источник: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_4b36eaa0e0460bc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_write](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#method-capi_e01127a75d27b729)

  Запишите форматированную string в консоль. (и обрабатывать escape-последовательности CSI)

  **Форма вызова `ic_term_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [isocline.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-389)

  Источник: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e01127a75d27b729).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_writef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11447)

  Напишите string в консоль и завершите ее новой string (и обработайте escape-последовательности CSI).

  **Форма вызова [`ic_term_writeln`](../../docs/core_catalog/bindings/ui.lm2#L11447):**

  ```lm2
  ui\terminal\isocline\ic_term_writeln(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-383)

  Источник: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_1e4f6762a2e26e9d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_writeln](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11774)

  Печать в формате с разметкой bbcode.

  **Форма вызова [`ic_vprintf`](../../docs/core_catalog/bindings/ui.lm2#L11774):**

  ```lm2
  ui\terminal\isocline\ic_vprintf(input_fmt input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-118)

  Источник: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_204c76298c197590).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_vprintf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12765)

  **Форма вызова [`vterm_copy_cells`](../../docs/core_catalog/bindings/ui.lm2#L12765):**

  ```lm2
  ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-374)

  Источник: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_019a709477c59251).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L13071)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_input_write`](../../docs/core_catalog/bindings/ui.lm2#L13071):**

  ```lm2
  ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-111)

  Источник: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1c04d5e5b12cc7e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L13166)

  Это тоже

  **Форма вызова [`vterm_output_read`](../../docs/core_catalog/bindings/ui.lm2#L13166):**

  ```lm2
  ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-251)

  Источник: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_2f4df65fd6cac47e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13438)

  **Форма вызова [`vterm_screen_flush_damage`](../../docs/core_catalog/bindings/ui.lm2#L13438):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1074)

  Источник: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fd754292cb5c7dd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Шаблон вызова: `ui\terminal\vterm_input_write`

Передача трёх ASCII-байтов ABC новому виртуальному терминалу 2 × 4 и проверка обработки всех трёх байтов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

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

[Пример LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L63) · [Проверка LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lm2#L90)

Статус исполнения проверок: `NOT_RUN`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал для запроса занятого места, свободного места или общей ёмкости выходного буфера в байтах. |
| `screen`, `pos`, `cell` | Get_cell читает ячейку screen в позиции pos и записывает её описание в cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13485)

  **Форма вызова [`vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/ui.lm2#L13485):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-241)

  Источник: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_bc77f92f848ea8a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13490)

  **Форма вызова [`vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/ui.lm2#L13490):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-246)

  Источник: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1e940cdd92a9508d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13497)

  Эти буферные function работают только в том случае, если не установлен выходной callback. Они устарели и будут удалены в более поздней версии.

  **Форма вызова [`vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/ui.lm2#L13497):**

  ```lm2
  ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-236)

  Источник: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_4189fea112c1b213).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13219)

  Копирование внутреннего представления ячейки экрана во внешнее

  **Форма вызова [`vterm_screen_get_cell`](../../docs/core_catalog/bindings/ui.lm2#L13219):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-971)

  Источник: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_785d273718067876).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, выходные байты которого получает обработчик. |
| `func`, `user` | Callback получает выходной буфер, его длину и user вместо накопления этих байтов для output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L13151)

  **Форма вызова [`vterm_output_set_callback`](../../docs/core_catalog/bindings/ui.lm2#L13151):**

  ```lm2
  ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-138)

  Источник: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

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

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13410)

  **Форма вызова [`vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/ui.lm2#L13410):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keyboard.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-222)

  Источник: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_90536870260477b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L13057)

  **Форма вызова [`vterm_keyboard_key`](../../docs/core_catalog/bindings/ui.lm2#L13057):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keyboard.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-128)

  Источник: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f505fd0f1bb22226).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13415)

  **Форма вызова [`vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/ui.lm2#L13415):**

  ```lm2
  ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keyboard.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=ru#line-216)

  Источник: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_7aa2b2b1cb10b997).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L13125)

  **Форма вызова [`vterm_mouse_button`](../../docs/core_catalog/bindings/ui.lm2#L13125):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mouse.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-73)

  Источник: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_efd529beb786bf8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L13110)

  **Форма вызова [`vterm_mouse_move`](../../docs/core_catalog/bindings/ui.lm2#L13110):**

  ```lm2
  ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mouse.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=ru#line-54)

  Источник: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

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

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12843)

  переместить прямоугольник

  **Форма вызова [`vterm_rect_move`](../../docs/core_catalog/bindings/ui.lm2#L12843):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [vterm.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-58)

  Источник: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_458aa5ed4a42d0b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12784)

  **Форма вызова [`vterm_scroll_rect`](../../docs/core_catalog/bindings/ui.lm2#L12784):**

  ```lm2
  ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-305)

  Источник: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fccd963344d5302c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13356)

  **Форма вызова [`vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/ui.lm2#L13356):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2139)

  Источник: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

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

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L12152)

  ------------------------------------------------------------ Интерфейс -------------------------------------------------------------

  **Форма вызова [`ic_async_stop`](../../docs/core_catalog/bindings/ui.lm2#L12152):**

  ```lm2
  ui\terminal\isocline\ic_async_stop()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-153)

  Источник: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_f93fe91368a8df4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_async_stop](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11993)

  Установите стиль символов, начиная с позиции `pos`.

  **Форма вызова [`ic_highlight`](../../docs/core_catalog/bindings/ui.lm2#L11993):**

  ```lm2
  ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [highlight.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-106)

  Источник: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_9741ce80f92e34e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11977)

  Экспериментально: Удобная function выделения с помощью bb-кодов. Может быть вызван в callback `ic_highlight_fun_t` для раскрашивания `input` с использованием предоставленного ввода `formatted`, который представляет собой стиль `input` с bb-кодами. Содержимое `formatted` без тегов bbcode должно точно соответствовать `input`.

  **Форма вызова [`ic_highlight_formatted`](../../docs/core_catalog/bindings/ui.lm2#L11977):**

  ```lm2
  ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [highlight.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-111)

  Источник: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d7f50b7bf1ecd77c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_highlight_formatted](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11414)

  Удобство: начинается ли string `s` с заданного `prefix`, игнорируя регистр (ascii)?

  **Форма вызова [`ic_istarts_with`](../../docs/core_catalog/bindings/ui.lm2#L11414):**

  ```lm2
  ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [common.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-103)

  Источник: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_641e05dcd89c8be1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_istarts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11421)

  Удобство: string `s` начинается с заданного `prefix`?

  **Форма вызова [`ic_starts_with`](../../docs/core_catalog/bindings/ui.lm2#L11421):**

  ```lm2
  ui\terminal\isocline\ic_starts_with(input_s input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-80)

  Источник: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_687d1351069a49c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_starts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)

- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12225)

  Достаточно ли у нас уже завершенных проектов и стоит ли нам возвращаться, если это возможно? (для улучшения задержки)

  **Форма вызова [`ic_stop_completing`](../../docs/core_catalog/bindings/ui.lm2#L12225):**

  ```lm2
  ui\terminal\isocline\ic_stop_completing(input_cenv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-165)

  Источник: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5c9430ea973b3a65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_stop_completing](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11402)

  Дублируйте string, используя текущий memory allocator.

  **Форма вызова [`ic_strdup`](../../docs/core_catalog/bindings/ui.lm2#L11402):**

  ```lm2
  ui\terminal\isocline\ic_strdup(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-344)

  Источник: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_cbe84f70431e3246).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_strdup](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L12098)

  Установите атрибут текста полужирным шрифтом.

  **Форма вызова [`ic_term_bold`](../../docs/core_catalog/bindings/ui.lm2#L12098):**

  ```lm2
  ui\terminal\isocline\ic_term_bold(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-420)

  Источник: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_28cc46224cff211a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_bold](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12179)

  Вызовите это, когда закончите с function терминала.

  **Форма вызова [`ic_term_done`](../../docs/core_catalog/bindings/ui.lm2#L12179):**

  ```lm2
  ui\terminal\isocline\ic_term_done()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-365)

  Источник: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e446d263db9c2f4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_done](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L12104)

  Установите для атрибута текста курсив.

  **Форма вызова [`ic_term_italic`](../../docs/core_catalog/bindings/ui.lm2#L12104):**

  ```lm2
  ui\terminal\isocline\ic_term_italic(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-430)

  Источник: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_29f3f8112c79c04e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_italic](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L12110)

  Установите текстовый атрибут для обратного видео.

  **Форма вызова [`ic_term_reverse`](../../docs/core_catalog/bindings/ui.lm2#L12110):**

  ```lm2
  ui\terminal\isocline\ic_term_reverse(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-435)

  Источник: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e1e6569a5de43718).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_reverse](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L12116)

  Установите для атрибута текста значение подчеркивания.

  **Форма вызова [`ic_term_underline`](../../docs/core_catalog/bindings/ui.lm2#L12116):**

  ```lm2
  ui\terminal\isocline\ic_term_underline(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-425)

  Источник: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_726446a333202550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_underline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13521)

  Удобный макрос для значений по умолчанию из field компоновщика.

  **Форма вызова [`vterm_build`](../../docs/core_catalog/bindings/ui.lm2#L13521):**

  ```lm2
  ui\terminal\libvterm\vterm_build(input_builder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-51)

  Источник: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f1bdb717b32b3dfe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13388)

  **Форма вызова [`vterm_obtain_screen`](../../docs/core_catalog/bindings/ui.lm2#L13388):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_screen(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1021)

  Источник: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1a9f4034070d4c76).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13397)

  **Форма вызова [`vterm_obtain_state`](../../docs/core_catalog/bindings/ui.lm2#L13397):**

  ```lm2
  ui\terminal\libvterm\vterm_obtain_state(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2059)

  Источник: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_d1da4cd62d5f5846).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12494)

  упорядочить точки по порядку потока на экране

  **Форма вызова [`vterm_pos_cmp`](../../docs/core_catalog/bindings/ui.lm2#L12494):**

  ```lm2
  ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [vterm.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-38)

  Источник: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_e5cf20a7d347d0f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12750)

  true, если прямоугольник содержит точку

  **Форма вызова [`vterm_rect_contains`](../../docs/core_catalog/bindings/ui.lm2#L12750):**

  ```lm2
  ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [vterm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=ru#line-51)

  Источник: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_eaa1e66a9ccf2476).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13461)

  **Форма вызова [`vterm_state_focus_in`](../../docs/core_catalog/bindings/ui.lm2#L13461):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_in(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2239)

  Источник: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_faf312a9966e23c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13466)

  **Форма вызова [`vterm_state_focus_out`](../../docs/core_catalog/bindings/ui.lm2#L13466):**

  ```lm2
  ui\terminal\libvterm\vterm_state_focus_out(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2245)

  Источник: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_a14240399b2d9956).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12954)

  **Форма вызова [`vterm_state_send_selection`](../../docs/core_catalog/bindings/ui.lm2#L12954):**

  ```lm2
  ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2268)

  Источник: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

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

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L12017)

  Отключите или включите автоматическое завершение табуляции после завершения, чтобы максимально расширить его, если завершения уникальны. (отключено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_auto_tab`](../../docs/core_catalog/bindings/ui.lm2#L12017):**

  ```lm2
  ui\terminal\isocline\ic_enable_auto_tab(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-225)

  Источник: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8b28f10be45f8b3b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_auto_tab](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L12024)

  Отключить или включить звук (включено по умолчанию). Звуковой сигнал используется, например, когда вкладка не может найти завершение. Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_beep`](../../docs/core_catalog/bindings/ui.lm2#L12024):**

  ```lm2
  ui\terminal\isocline\ic_enable_beep(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-190)

  Источник: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_80c8c2b51174a179).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_beep](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L12030)

  Включить автоматическую вставку скобок (включено по умолчанию).

  **Форма вызова [`ic_enable_brace_insertion`](../../docs/core_catalog/bindings/ui.lm2#L12030):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-300)

  Источник: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_e8b4777b3c3a90ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_brace_insertion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L12036)

  Включить подсветку совпадающих фигурных скобок (и выделение несовпадающих фигурных скобок при ошибке).`

  **Форма вызова [`ic_enable_brace_matching`](../../docs/core_catalog/bindings/ui.lm2#L12036):**

  ```lm2
  ui\terminal\isocline\ic_enable_brace_matching(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-281)

  Источник: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_15dd6f79bd8d6688).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_brace_matching](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L12048)

  Отключить или включить предварительный просмотр выбора завершения (включено по умолчанию). Возвращает предыдущий параметр.

  **Форма вызова [`ic_enable_completion_preview`](../../docs/core_catalog/bindings/ui.lm2#L12048):**

  ```lm2
  ui\terminal\isocline\ic_enable_completion_preview(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-232)

  Источник: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_622cbac067f022e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_completion_preview](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L12055)

  Отключите или включите подсветку синтаксиса (включено по умолчанию). Это применяется независимо от того, был ли установлен callback подсветки синтаксиса (`ic_set_highlighter`). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_highlight`](../../docs/core_catalog/bindings/ui.lm2#L12055):**

  ```lm2
  ui\terminal\isocline\ic_enable_highlight(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-267)

  Источник: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2a95c471382a3a05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L12062)

  Отключить или включить подсказку (по умолчанию включено). Показывает встроенную подсказку, когда существует одно возможное завершение.

  **Результат:** предыдущую настройку.

  **Форма вызова [`ic_enable_hint`](../../docs/core_catalog/bindings/ui.lm2#L12062):**

  ```lm2
  ui\terminal\isocline\ic_enable_hint(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-246)

  Источник: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2322d43fc14d4e73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_hint](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L12076)

  Отключить или включить отображение коротких справочных сообщений для поиска по истории и т. д. (полная справка всегда отображается при нажатии F1, независимо от этой настройки)

  **Результат:** предыдущую настройку.

  **Форма вызова [`ic_enable_inline_help`](../../docs/core_catalog/bindings/ui.lm2#L12076):**

  ```lm2
  ui\terminal\isocline\ic_enable_inline_help(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-274)

  Источник: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_dfc58e9acc2bffe6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_inline_help](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L12082)

  Отключите или включите многострочный ввод (включено по умолчанию). Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_multiline`](../../docs/core_catalog/bindings/ui.lm2#L12082):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-183)

  Источник: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_422d348f9b1d291d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_multiline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L12089)

  Отключите или включите автоматическое определение строк продолжения при многострочном вводе, чтобы оно соответствовало первоначальному запросу. Возвращает предыдущую настройку.

  **Форма вызова [`ic_enable_multiline_indent`](../../docs/core_catalog/bindings/ui.lm2#L12089):**

  ```lm2
  ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-239)

  Источник: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_98333dcc06c73619).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_enable_multiline_indent](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11813)

  Установите обработчик завершения по умолчанию.

  **Форма вызова [`ic_set_default_completer`](../../docs/core_catalog/bindings/ui.lm2#L11813):**

  ```lm2
  ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-291)

  Источник: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3393fa33dc42a126).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_default_completer](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L12005)

  Установите подсветку синтаксиса. Может быть только одна function выделения, повторная установка которой отключает предыдущую.

  **Форма вызова [`ic_set_default_highlighter`](../../docs/core_catalog/bindings/ui.lm2#L12005):**

  ```lm2
  ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-327)

  Источник: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_8d62eb5031ab95ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_default_highlighter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11342)

  Установите соответствующие пары скобок для автоматической вставки. Передайте `NULL` для `()[]{}\"\"''` по умолчанию.

  **Форма вызова [`ic_set_insertion_braces`](../../docs/core_catalog/bindings/ui.lm2#L11342):**

  ```lm2
  ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-307)

  Источник: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_a50a297a2d4013fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_insertion_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11348)

  Установите соответствующие пары скобок. Передайте `NULL` для `"()[]{}"` по умолчанию.

  **Форма вызова [`ic_set_matching_braces`](../../docs/core_catalog/bindings/ui.lm2#L11348):**

  ```lm2
  ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-288)

  Источник: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_80a212c5dc28c113).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_matching_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11376)

  **Форма вызова [`ic_set_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L11376):**

  ```lm2
  ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-178)

  Источник: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_d8d999215646486a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11581)

  Установите задержку в миллисекундах для чтения escape-последовательностей, чтобы отличить одиночный ESC от начала escape-последовательности. По умолчанию установлено значение 100 мс и 10 мс, но оно может быть увеличено при работе с очень медленными терминалами.

  **Форма вызова [`ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/ui.lm2#L11581):**

  ```lm2
  ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-260)

  Источник: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_6c5fcf7acf42bfcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_set_tty_esc_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13179)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13179):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-388)

  Источник: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_73924eec648e5832).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L13138)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/ui.lm2#L13138):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-399)

  Источник: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_4452c67a1ff86acb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12866)

  Псевдоним обратной совместимости на короткое время, когда он был в 0.3-RC1.

  **Форма вызова [`vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/ui.lm2#L12866):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1043)

  Источник: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_05c683806eaffc60).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12887)

  **Форма вызова [`vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/ui.lm2#L12887):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1032)

  Источник: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_ed1341e7a5f773e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12914)

  **Форма вызова [`vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L12914):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1053)

  Источник: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f0098d09cae5d12a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12854)

  **Форма вызова [`vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/ui.lm2#L12854):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1091)

  Источник: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_aee53d16e0045d42).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12927)

  **Форма вызова [`vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L12927):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1064)

  Источник: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_886cfa9f8a24aec6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12965)

  **Форма вызова [`vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/ui.lm2#L12965):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pen.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=ru#line-271)

  Источник: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_11e3f68f71657fea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13031)

  **Форма вызова [`vterm_state_set_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13031):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2144)

  Источник: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_63fc385ca2cbf368).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13018)

  **Форма вызова [`vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/ui.lm2#L13018):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2256)

  Источник: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_da1727c93f89e1a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12941)

  **Форма вызова [`vterm_state_set_termprop`](../../docs/core_catalog/bindings/ui.lm2#L12941):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2181)

  Источник: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_8c3ccc8ff2f4f1e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L13044)

  **Форма вызова [`vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/ui.lm2#L13044):**

  ```lm2
  ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2164)

  Источник: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_ea995af0b7f35903).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

P — память, выделенная isocline, для ic_free. Vt — терминал VTerm для vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12208)

  Освободите потенциально пользовательский pointer выделения (в частности, результат, возвращаемый из `ic_readline`)

  **Форма вызова [`ic_free`](../../docs/core_catalog/bindings/ui.lm2#L12208):**

  ```lm2
  ui\terminal\isocline\ic_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-334)

  Источник: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_687bed36b02f2175).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_free](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13405)

  **Фрагмент исходного примера:**

  ```c
    }

    printf("\n");

    close(fd);
    vterm_free(vt);

    return 0;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_free`](../../docs/core_catalog/bindings/ui.lm2#L13405):**

  ```lm2
  ui\terminal\libvterm\vterm_free(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-84)

  Источник: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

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

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12126)

  Получите текущий маркер приглашения продолжения.

  **Форма вызова [`ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12126):**

  ```lm2
  ui\terminal\isocline\ic_get_continuation_prompt_marker()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-173)

  Источник: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5f0f01bf97f0d71a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_get_continuation_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12132)

  Получите текущий маркер подсказки.

  **Форма вызова [`ic_get_prompt_marker`](../../docs/core_catalog/bindings/ui.lm2#L12132):**

  ```lm2
  ui\terminal\isocline\ic_get_prompt_marker()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-168)

  Источник: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_2b0d81eabe873216).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_get_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12219)

  Есть ли у нас уже какие-то доработки?

  **Форма вызова [`ic_has_completions`](../../docs/core_catalog/bindings/ui.lm2#L12219):**

  ```lm2
  ui\terminal\isocline\ic_has_completions(input_cenv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [completions.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-161)

  Источник: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_997c2493e3e5d4c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_has_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12725)

  **Форма вызова [`vterm_check_version`](../../docs/core_catalog/bindings/ui.lm2#L12725):**

  ```lm2
  ui\terminal\libvterm\vterm_check_version(input_major input_minor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-415)

  Источник: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_f67aa59dbb9b9df8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12514)

  **Форма вызова [`vterm_get_prop_type`](../../docs/core_catalog/bindings/ui.lm2#L12514):**

  ```lm2
  ui\terminal\libvterm\vterm_get_prop_type(input_prop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-287)

  Источник: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_30fadd04f31dc713).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13369)

  **Форма вызова [`vterm_get_size`](../../docs/core_catalog/bindings/ui.lm2#L13369):**

  ```lm2
  ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-108)

  Источник: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_04ecb73768a778a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13379)

  **Форма вызова [`vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13379):**

  ```lm2
  ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=ru#line-394)

  Источник: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b56507befabaa18b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13425)

  **Форма вызова [`vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13425):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1059)

  Источник: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_c0e2b2ac90c6fc92).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13430)

  **Форма вызова [`vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13430):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1069)

  Источник: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_cd6e95f0fd7d1944).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13204)

  **Форма вызова [`vterm_screen_is_eol`](../../docs/core_catalog/bindings/ui.lm2#L13204):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-1009)

  Источник: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_1efba1fdf20de5cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L13095)

  **Форма вызова [`vterm_set_size`](../../docs/core_catalog/bindings/ui.lm2#L13095):**

  ```lm2
  ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-116)

  Источник: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_b7a6ef968218c237).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13448)

  **Форма вызова [`vterm_state_get_cbdata`](../../docs/core_catalog/bindings/ui.lm2#L13448):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2159)

  Источник: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_c137b70e854df2ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13306)

  **Форма вызова [`vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/ui.lm2#L13306):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2251)

  Источник: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_fb542d4f37658ab1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13453)

  **Форма вызова [`vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/ui.lm2#L13453):**

  ```lm2
  ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2176)

  Источник: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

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

  Источник: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_657f2b3320c8eced).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_init_custom_alloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12246)

  Выделить с помощью текущего memory allocator.

  **Форма вызова [`ic_malloc`](../../docs/core_catalog/bindings/ui.lm2#L12246):**

  ```lm2
  ui\terminal\isocline\ic_malloc(input_sz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [isocline.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-339)

  Источник: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_5e2f6139bac65a1b).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_malloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12192)

  ------------------------------------------------------------ Терминал -------------------------------------------------------------

  **Форма вызова [`ic_term_init`](../../docs/core_catalog/bindings/ui.lm2#L12192):**

  ```lm2
  ui\terminal\isocline\ic_term_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-359)

  Источник: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_3957c08faa95c2f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_init](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12198)

  Сбросьте атрибуты текста.

  **Форма вызова [`ic_term_reset`](../../docs/core_catalog/bindings/ui.lm2#L12198):**

  ```lm2
  ui\terminal\isocline\ic_term_reset()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [isocline.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-402)

  Источник: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#method-capi_fd31b148a34a0d13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Репозиторий: isocline: ic_term_reset](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12737)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Файл с текстом и экранированными последовательностями либо stdin; тестовые двоичные и медиафайлы не требуются.

  **Форма вызова [`vterm_new`](../../docs/core_catalog/bindings/ui.lm2#L12737):**

  ```lm2
  ui\terminal\libvterm\vterm_new(input_rows input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-30)

  Источник: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_89640449f9e1bbb3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12801)

  Эти ярлыки обычно не рекомендуются в пользу простого использования vterm_build().

  **Форма вызова [`vterm_new_with_allocator`](../../docs/core_catalog/bindings/ui.lm2#L12801):**

  ```lm2
  ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vterm.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=ru#line-38)

  Источник: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_492ac9a7dec72247).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12876)

  **Форма вызова [`vterm_screen_reset`](../../docs/core_catalog/bindings/ui.lm2#L12876):**

  ```lm2
  ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [screen.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=ru#line-902)

  Источник: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_5ce61d39f0b6a75b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12975)

  **Форма вызова [`vterm_state_reset`](../../docs/core_catalog/bindings/ui.lm2#L12975):**

  ```lm2
  ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [state.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=ru#line-2072)

  Источник: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_libvterm.ru.md#method-capi_19941ef2b7805c22).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Эмулятор терминала](https://ru.wikipedia.org/wiki/%D0%AD%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80_%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D0%B0) · [Исходники автора: libvterm](https://www.leonerd.org.uk/code/libvterm/)

[Все группы операторов](../operators.ru.md)
