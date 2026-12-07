# text_hash_extra:isocline — справка по методам

Закреплённая версия исходников: `1.1.0`. Лицензия: MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_21b85d747195a51c"></a>
## `ic_add_completion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `completion` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )
```

В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. (string завершения копируется по изоклине, ее не нужно сохранять или выделять).

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

**Native result:** `bool`.

**Форма вызова [`ic_add_completion`](../ui.lm2#L10415):**

```lm2
ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)


<a id="method-capi_786036d83e0e4089"></a>
## `ic_add_completion_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `completion` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `display` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `help` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )
```

В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. `display` используется для отображения завершения в меню завершения, а `help` отображается, например, для подсказок. По умолчанию оба могут быть `NULL`. (все копируются по изоклине и их не нужно сохранять или выделять).

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

**Native result:** `bool`.

**Форма вызова [`ic_add_completion_ex`](../ui.lm2#L10350):**

```lm2
ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)


<a id="method-capi_9e8bb2abb1549007"></a>
## `ic_add_completion_prim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `completion` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `display` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `help` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `delete_before` | `c.long` | — |
| `delete_after` | `c.long` | — |

```c
bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )
```

Примитивное завершение, не может использоваться с большинством трансформаторов (таких как `ic_complete_word` и `ic_complete_qword`). По завершении `delete_before` _bytes_  удаляется перед позицией курсора, `delete_after` _bytes_  удаляется после курсора и, наконец, `completion` вставляется. `display` используется для отображения завершения в меню завершения, а `help` отображается с подсказкой. И `display`, и `help` могут быть NULL. (все копируются по изоклине и их не нужно сохранять или выделять).

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

**Native result:** `bool`.

**Форма вызова [`ic_add_completion_prim`](../ui.lm2#L10291):**

```lm2
ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)


<a id="method-capi_74fe044a4c08fee3"></a>
## `ic_add_completions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `completions` | `c.lmx_text_hash_extra_isocline_readonly_char_e2e066f413` | — |

```c
bool ic_add_completions ( ic_completion_env_t * cenv , const char * prefix , const char * * completions )
```

В callback завершения (обычно из ic_complete_word()) используйте эту function для добавления дополнений. array `completions` должен завершаться элементом NULL, и все элементы добавляются как дополнения, если они начинаются с `prefix`.

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

------------------------------------------------------------- Полные function
-------------------------------------------------------------

**Native result:** `bool`.

**Форма вызова [`ic_add_completions`](../ui.lm2#L10308):**

```lm2
ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191) · [isocline.h:197](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)


<a id="method-capi_f93fe91368a8df4e"></a>
## `ic_async_stop`

### Аргументы

Без аргументов.

```c
bool ic_async_stop ( void )
```

------------------------------------------------------------ Интерфейс -------------------------------------------------------------

**Native result:** `bool`.

**Форма вызова [`ic_async_stop`](../ui.lm2#L10470):**

```lm2
ui\terminal\isocline\ic_async_stop()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)


<a id="method-capi_431c8368cb0a34c1"></a>
## `ic_char_is_digit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_digit ( const char * s , long len )
```

Удобство: class символов для цифр (`[0-9]`).

**Native result:** `bool`.

**Форма вызова [`ic_char_is_digit`](../ui.lm2#L10084):**

```lm2
ui\terminal\isocline\ic_char_is_digit(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479) · [isocline.h:480](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)


<a id="method-capi_4f68658d91d0157b"></a>
## `ic_char_is_filename_letter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_filename_letter ( const char * s , long len )
```

Удобство: class символов для букв имени файла (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

Удобство: class символов для букв имени файла (`[^ \t\r\n`@$><=;|&{(]`).

**Native result:** `bool`.

**Форма вызова [`ic_char_is_filename_letter`](../ui.lm2#L10091):**

```lm2
ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488) · [isocline.h:489](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)


<a id="method-capi_383867abf4cdf41d"></a>
## `ic_char_is_hexdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_hexdigit ( const char * s , long len )
```

Удобство: class символов для шестнадцатеричных цифр (`[A-Fa-f0-9]`).

**Native result:** `bool`.

**Форма вызова [`ic_char_is_hexdigit`](../ui.lm2#L10098):**

```lm2
ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482) · [isocline.h:483](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)


<a id="method-capi_10c607ac1a8c31d5"></a>
## `ic_char_is_idletter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_idletter ( const char * s , long len )
```

Удобство: class символов для букв-идентификаторов (`[A-Za-z0-9_-]` и любой юникод > 0x80).

**Native result:** `bool`.

**Форма вызова [`ic_char_is_idletter`](../ui.lm2#L10105):**

```lm2
ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485) · [isocline.h:486](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)


<a id="method-capi_b92b4ce8654985ba"></a>
## `ic_char_is_letter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_letter ( const char * s , long len )
```

Удобство: class символов для букв (`[A-Za-z]` и любой юникод >0x80).

**Native result:** `bool`.

**Форма вызова [`ic_char_is_letter`](../ui.lm2#L10112):**

```lm2
ui\terminal\isocline\ic_char_is_letter(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476) · [isocline.h:477](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)


<a id="method-capi_e821a131fb52d595"></a>
## `ic_char_is_nonseparator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_nonseparator ( const char * s , long len )
```

Удобство: class символов для неразделителей.

**Native result:** `bool`.

**Форма вызова [`ic_char_is_nonseparator`](../ui.lm2#L10119):**

```lm2
ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473) · [isocline.h:474](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)


<a id="method-capi_179df7be17a1b099"></a>
## `ic_char_is_nonwhite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_nonwhite ( const char * s , long len )
```

Удобство: class символов для непробельных `[^ \t\r\n]`.

**Native result:** `bool`.

**Форма вызова [`ic_char_is_nonwhite`](../ui.lm2#L10126):**

```lm2
ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465) · [isocline.h:466](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)


<a id="method-capi_d86adefe37be8572"></a>
## `ic_char_is_separator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_separator ( const char * s , long len )
```

Удобство: class символов для разделителей. (``[ \t\r\n,.;:/\\(){}\[\]]``.) Используется для границ слов на изоклине.

Удобство: class символов для разделителей `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

**Native result:** `bool`.

**Форма вызова [`ic_char_is_separator`](../ui.lm2#L10134):**

```lm2
ui\terminal\isocline\ic_char_is_separator(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468) · [isocline.h:471](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)


<a id="method-capi_d8ef1e0e6a226db6"></a>
## `ic_char_is_white`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `len` | `c.long` | — |

```c
bool ic_char_is_white ( const char * s , long len )
```

Удобство: class символов для пробелов `[ \t\r\n]`.

**Native result:** `bool`.

**Форма вызова [`ic_char_is_white`](../ui.lm2#L10141):**

```lm2
ui\terminal\isocline\ic_char_is_white(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462) · [isocline.h:463](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)


<a id="method-capi_5905a580de9b7c96"></a>
## `ic_complete_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `dir_separator` | `char` | — |
| `roots` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `extensions` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )
```

Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым ("."). Если `extensions` — это NULL, любое расширение будет соответствовать. Каждый корневой каталог должен заканчиваться разделителем каталогов _not_. Если каталог завершен, в конец добавляется `dir_separator`, если это не `0`. Обычно `dir_separator` — это `/`, но в системах Windows его можно установить на `\\`. Например: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (здесь уже используется ic_complete_quoted_word(), поэтому не вызывайте его из обработчика слов).

**Native result:** `void`.

**Форма вызова [`ic_complete_filename`](../ui.lm2#L10401):**

```lm2
ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)


<a id="method-capi_5c5092158630d737"></a>
## `ic_complete_qword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `fun` | `@c.ic_completer_fun_t` | — |
| `is_word_char` | `@c.ic_is_char_class_fun_t` | — |

```c
void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются. Например, завершая `hello world`, `fun` всегда просто завершает `hel` или `hello w` до `hello world`, но в зависимости от ввода пользователя он будет завершен как: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` с соответствующими кавычками и escape-символами. Если `is_word_char` — NULL, используется `&ic_char_is_nonseparator` по умолчанию.

**Native result:** `void`.

см.: ic_complete_quoted_word() для настройки границы слова, кавычек и т. д.

**Форма вызова [`ic_complete_qword`](../ui.lm2#L10368):**

```lm2
ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)


<a id="method-capi_348e806bef8cd59e"></a>
## `ic_complete_qword_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `fun` | `c.ic_completer_fun_t` | — |
| `is_word_char` | `@c.ic_is_char_class_fun_t` | — |
| `escape_char` | `char` | — |
| `quote_chars` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )
```

Заполните _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `is_word_char` — это набор символов, которые являются частью "word". Используйте NULL по умолчанию (`&ic_char_is_nonseparator`). `escape_char` — это escape-символ, обычно `\`, но используйте 0, чтобы не было escape-символов. `quote_chars` определяет котировки, используйте NULL для котировок `"\'\""` по умолчанию.

**Native result:** `void`.

см.: ic_complete_word(), который использует значения по умолчанию для `non_word_chars`, `quote_chars`  и `\` для escape-символов.

**Форма вызова [`ic_complete_qword_ex`](../ui.lm2#L10331):**

```lm2
ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)


<a id="method-capi_1d78493910db1d65"></a>
## `ic_complete_word`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `fun` | `@c.ic_completer_fun_t` | — |
| `is_word_char` | `@c.ic_is_char_class_fun_t` | — |

```c
void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Заполните _word_ (т. е. _token_). Вызывает предоставленную пользователем function `fun` для завершения на текущем _word_. Эту function должны использовать почти все средства завершения, предоставленные пользователем. Если `is_word_char` — NULL, используется значение по умолчанию `&ic_char_is_nonseparator`. `prefix`, переданный в `fun`, модифицируется так, чтобы содержать только текущее слово, а любые результаты из `ic_add_completion` автоматически корректируются для замены этой части. Например, при вводе "hello w" пользователь `fun` получает только `w` и может просто завершить "world", в результате чего получится "hello world" без необходимости учитывать `delete_before` и т. д.

**Native result:** `void`.

см.: ic_complete_qword() для завершения цитируемых и экранированных token.

**Форма вызова [`ic_complete_word`](../ui.lm2#L10380):**

```lm2
ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)


<a id="method-capi_629408f068cd8c4f"></a>
## `ic_completion_arg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `c.lmx_text_hash_extra_isocline_readonly_ic_completion_env_t_bcb1876fa4` | — |

```c
void * ic_completion_arg ( const ic_completion_env_t * cenv )
```

Получите argument завершения, переданный в `ic_set_completer`.

**Native result:** `void *`.

**Форма вызова [`ic_completion_arg`](../ui.lm2#L10012):**

```lm2
ui\terminal\isocline\ic_completion_arg(input_cenv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)


<a id="method-capi_2ba5b3b835203e44"></a>
## `ic_completion_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@c.ic_completion_env_t` | — |
| `cursor` | `@c.long` | — |

```c
const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )
```

**Native result:** `const char *`.

**Форма вызова `ic_completion_input`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b28f10be45f8b3b"></a>
## `ic_enable_auto_tab`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_auto_tab ( bool enable )
```

Отключите или включите автоматическое завершение табуляции после завершения, чтобы максимально расширить его, если завершения уникальны. (отключено по умолчанию). Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_auto_tab`](../ui.lm2#L9750):**

```lm2
ui\terminal\isocline\ic_enable_auto_tab(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)


<a id="method-capi_80c8c2b51174a179"></a>
## `ic_enable_beep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_beep ( bool enable )
```

Отключить или включить звук (включено по умолчанию). Звуковой сигнал используется, например, когда вкладка не может найти завершение. Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_beep`](../ui.lm2#L9757):**

```lm2
ui\terminal\isocline\ic_enable_beep(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)


<a id="method-capi_e8b4777b3c3a90ca"></a>
## `ic_enable_brace_insertion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_brace_insertion ( bool enable )
```

Включить автоматическую вставку скобок (включено по умолчанию).

**Native result:** `bool`.

**Форма вызова [`ic_enable_brace_insertion`](../ui.lm2#L9763):**

```lm2
ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)


<a id="method-capi_15dd6f79bd8d6688"></a>
## `ic_enable_brace_matching`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_brace_matching ( bool enable )
```

Включить подсветку совпадающих фигурных скобок (и выделение несовпадающих фигурных скобок при ошибке).`

**Native result:** `bool`.

**Форма вызова [`ic_enable_brace_matching`](../ui.lm2#L9769):**

```lm2
ui\terminal\isocline\ic_enable_brace_matching(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)


<a id="method-capi_24d07236d0cdd56d"></a>
## `ic_enable_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_color ( bool enable )
```

Отключите или включите цветной вывод (включено по умолчанию). Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_color`](../ui.lm2#L9775):**

```lm2
ui\terminal\isocline\ic_enable_color(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)


<a id="method-capi_622cbac067f022e1"></a>
## `ic_enable_completion_preview`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_completion_preview ( bool enable )
```

Отключить или включить предварительный просмотр выбора завершения (включено по умолчанию). Возвращает предыдущий параметр.

**Native result:** `bool`.

**Форма вызова [`ic_enable_completion_preview`](../ui.lm2#L9781):**

```lm2
ui\terminal\isocline\ic_enable_completion_preview(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)


<a id="method-capi_2a95c471382a3a05"></a>
## `ic_enable_highlight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_highlight ( bool enable )
```

Отключите или включите подсветку синтаксиса (включено по умолчанию). Это применяется независимо от того, был ли установлен callback подсветки синтаксиса (`ic_set_highlighter`). Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_highlight`](../ui.lm2#L9788):**

```lm2
ui\terminal\isocline\ic_enable_highlight(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)


<a id="method-capi_2322d43fc14d4e73"></a>
## `ic_enable_hint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_hint ( bool enable )
```

Отключить или включить подсказку (по умолчанию включено). Показывает встроенную подсказку, когда существует одно возможное завершение.

**Результат:** предыдущую настройку.

**Форма вызова [`ic_enable_hint`](../ui.lm2#L9795):**

```lm2
ui\terminal\isocline\ic_enable_hint(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)


<a id="method-capi_a2e86ada4ec39d1c"></a>
## `ic_enable_history_duplicates`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_history_duplicates ( bool enable )
```

Отключить или включить дублирование записей в истории (по умолчанию отключено). Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_history_duplicates`](../ui.lm2#L9801):**

```lm2
ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)


<a id="method-capi_dfc58e9acc2bffe6"></a>
## `ic_enable_inline_help`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_inline_help ( bool enable )
```

Отключить или включить отображение коротких справочных сообщений для поиска по истории и т. д. (полная справка всегда отображается при нажатии F1, независимо от этой настройки)

**Результат:** предыдущую настройку.

**Форма вызова [`ic_enable_inline_help`](../ui.lm2#L9809):**

```lm2
ui\terminal\isocline\ic_enable_inline_help(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)


<a id="method-capi_422d348f9b1d291d"></a>
## `ic_enable_multiline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_multiline ( bool enable )
```

Отключите или включите многострочный ввод (включено по умолчанию). Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_multiline`](../ui.lm2#L9815):**

```lm2
ui\terminal\isocline\ic_enable_multiline(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)


<a id="method-capi_98333dcc06c73619"></a>
## `ic_enable_multiline_indent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
bool ic_enable_multiline_indent ( bool enable )
```

Отключите или включите автоматическое определение строк продолжения при многострочном вводе, чтобы оно соответствовало первоначальному запросу. Возвращает предыдущую настройку.

**Native result:** `bool`.

**Форма вызова [`ic_enable_multiline_indent`](../ui.lm2#L9822):**

```lm2
ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)


<a id="method-capi_687bed36b02f2175"></a>
## `ic_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | — |

```c
void ic_free ( void * p )
```

Освободите потенциально пользовательский pointer выделения (в частности, результат, возвращаемый из `ic_readline`)

**Native result:** `void`.

**Форма вызова [`ic_free`](../ui.lm2#L10551):**

```lm2
ui\terminal\isocline\ic_free(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)


<a id="method-capi_5f0f01bf97f0d71a"></a>
## `ic_get_continuation_prompt_marker`

### Аргументы

Без аргументов.

```c
const char * ic_get_continuation_prompt_marker ( void )
```

Получите текущий маркер приглашения продолжения.

**Native result:** `const char *`.

**Форма вызова [`ic_get_continuation_prompt_marker`](../ui.lm2#L10479):**

```lm2
ui\terminal\isocline\ic_get_continuation_prompt_marker()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)


<a id="method-capi_2b0d81eabe873216"></a>
## `ic_get_prompt_marker`

### Аргументы

Без аргументов.

```c
const char * ic_get_prompt_marker ( void )
```

Получите текущий маркер подсказки.

**Native result:** `const char *`.

**Форма вызова [`ic_get_prompt_marker`](../ui.lm2#L10485):**

```lm2
ui\terminal\isocline\ic_get_prompt_marker()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)


<a id="method-capi_997c2493e3e5d4c7"></a>
## `ic_has_completions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `c.lmx_text_hash_extra_isocline_readonly_ic_completion_env_t_bcb1876fa4` | — |

```c
bool ic_has_completions ( const ic_completion_env_t * cenv )
```

Есть ли у нас уже какие-то доработки?

**Native result:** `bool`.

**Форма вызова [`ic_has_completions`](../ui.lm2#L9996):**

```lm2
ui\terminal\isocline\ic_has_completions(input_cenv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)


<a id="method-capi_9741ce80f92e34e8"></a>
## `ic_highlight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `henv` | `@c.ic_highlight_env_t` | — |
| `pos` | `c.long` | — |
| `count` | `c.long` | — |
| `style` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )
```

Установите стиль символов, начиная с позиции `pos`.

**Native result:** `void`.

**Форма вызова [`ic_highlight`](../ui.lm2#L10447):**

```lm2
ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)


<a id="method-capi_d7f50b7bf1ecd77c"></a>
## `ic_highlight_formatted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `henv` | `@c.ic_highlight_env_t` | — |
| `input` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `formatted` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )
```

Экспериментально: Удобная function выделения с помощью bb-кодов. Может быть вызван в callback `ic_highlight_fun_t` для раскрашивания `input` с использованием предоставленного ввода `formatted`, который представляет собой стиль `input` с bb-кодами. Содержимое `formatted` без тегов bbcode должно точно соответствовать `input`.

**Native result:** `void`.

**Форма вызова [`ic_highlight_formatted`](../ui.lm2#L10431):**

```lm2
ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)


<a id="method-capi_500d39e44a73e125"></a>
## `ic_history_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `entry` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_history_add ( const char * entry )
```

Добавить запись в историю

**Native result:** `void`.

**Форма вызова [`ic_history_add`](../ui.lm2#L9874):**

```lm2
ui\terminal\isocline\ic_history_add(input_entry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)


<a id="method-capi_abff5f08250e384c"></a>
## `ic_history_clear`

### Аргументы

Без аргументов.

```c
void ic_history_clear ( void )
```

Очистите историю.

**Native result:** `void`.

**Форма вызова [`ic_history_clear`](../ui.lm2#L10503):**

```lm2
ui\terminal\isocline\ic_history_clear()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)


<a id="method-capi_7421b425a9a54bdf"></a>
## `ic_history_remove_last`

### Аргументы

Без аргументов.

```c
void ic_history_remove_last ( void )
```

Удалить последнюю запись в истории. Последний возвращенный ввод из ic_readline() автоматически добавляется в историю; эта function удаляет его.

**Native result:** `void`.

**Форма вызова [`ic_history_remove_last`](../ui.lm2#L10510):**

```lm2
ui\terminal\isocline\ic_history_remove_last()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)


<a id="method-capi_657f2b3320c8eced"></a>
## `ic_init_custom_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_malloc` | `@c.ic_malloc_fun_t` | — |
| `_realloc` | `@c.ic_realloc_fun_t` | — |
| `_free` | `@c.ic_free_fun_t` | — |

```c
void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )
```

Инициализируйте с помощью пользовательских function распределения. Эту function следует вызывать как первую function в программе!

**Native result:** `void`.

**Форма вызова `ic_init_custom_alloc`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)


<a id="method-capi_bfb5c7eccd0dffdb"></a>
## `ic_is_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `pos` | `c.long` | — |
| `is_token_char` | `@c.ic_is_char_class_fun_t` | — |

```c
long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )
```

Удобство: если это начало token, верните длину. В противном случае верните 0.

Удобство: если это начало token, возвращает длину (или <= 0, если не найден).

**Native result:** `long`.

**Форма вызова [`ic_is_token`](../ui.lm2#L10177):**

```lm2
ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492) · [isocline.h:493](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)


<a id="method-capi_641e05dcd89c8be1"></a>
## `ic_istarts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
bool ic_istarts_with ( const char * s , const char * prefix )
```

Удобство: начинается ли string `s` с заданного `prefix`, игнорируя регистр (ascii)?

**Native result:** `bool`.

**Форма вызова [`ic_istarts_with`](../ui.lm2#L9921):**

```lm2
ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)


<a id="method-capi_5e2f6139bac65a1b"></a>
## `ic_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | — |

```c
void * ic_malloc ( size_t sz )
```

Выделить с помощью текущего memory allocator.

**Native result:** `void *`.

**Форма вызова [`ic_malloc`](../ui.lm2#L10562):**

```lm2
ui\terminal\isocline\ic_malloc(input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)


<a id="method-capi_6ec3857fc0d04bd9"></a>
## `ic_match_any_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `pos` | `c.long` | — |
| `is_token_char` | `@c.ic_is_char_class_fun_t` | — |
| `tokens` | `c.lmx_text_hash_extra_isocline_readonly_char_e2e066f413` | — |

```c
long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )
```

Удобство: совпадают ли какие-либо из указанных token? Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0. а `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 4.

Удобство: совпадают ли какие-либо из указанных token?
Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte).
Гарантирует несовпадение префиксов или суффиксов.
Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0.

**Native result:** `long`.

**Форма вызова [`ic_match_any_token`](../ui.lm2#L10215):**

```lm2
ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502) · [isocline.h:506](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)


<a id="method-capi_d6fdec3a5dc59fb4"></a>
## `ic_match_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `pos` | `c.long` | — |
| `is_token_char` | `@c.ic_is_char_class_fun_t` | — |
| `token` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )
```

Удобство: соответствует ли это указанному token? Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0. а `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` возвращает 3.

Удобство: соответствует ли это указанному token?
Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte).
Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0.

**Native result:** `long`.

**Форма вызова [`ic_match_token`](../ui.lm2#L10196):**

```lm2
ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495) · [isocline.h:499](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)


<a id="method-capi_9281e5076b28b044"></a>
## `ic_next_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `pos` | `c.long` | — |

```c
long ic_next_char ( const char * s , long pos )
```

Удобство: возвращает позицию следующей code point в string UTF-8  `s` из позиции `pos`. Возвращает `-1`, если `pos < 0` или `pos >= strlen(s)` (или другие ошибки).

**Native result:** `long`.

**Форма вызова [`ic_next_char`](../ui.lm2#L10154):**

```lm2
ui\terminal\isocline\ic_next_char(input_s input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)


<a id="method-capi_7bf81d9788fd6f6e"></a>
## `ic_prev_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `pos` | `c.long` | — |

```c
long ic_prev_char ( const char * s , long pos )
```

------------------------------------------------------------- Строковые помощники -------------------------------------------------------------

**Native result:** `long`.

**Форма вызова [`ic_prev_char`](../ui.lm2#L10162):**

```lm2
ui\terminal\isocline\ic_prev_char(input_s input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)


<a id="method-capi_9da3a00da448844b"></a>
## `ic_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_print ( const char * s )
```

**Native result:** `void`.

**Форма вызова [`ic_print`](../ui.lm2#L9946):**

```lm2
ui\terminal\isocline\ic_print(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e76b63a2d3af3e1"></a>
## `ic_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void ic_printf ( const char * fmt , ... )
```

Печать в формате с разметкой bbcode.

**Native result:** `void`.

см.: ic_print()

**Форма вызова `ic_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)


<a id="method-capi_8622c71372dcb45a"></a>
## `ic_println`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_println ( const char * s )
```

Печать с разметкой bbcode, заканчивающейся новой строкой.

**Native result:** `void`.

см.: ic_print()

**Форма вызова [`ic_println`](../ui.lm2#L9952):**

```lm2
ui\terminal\isocline\ic_println(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)


<a id="method-capi_209ce23533dedb8d"></a>
## `ic_readline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_text` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | Текст подсказки может быть NULL по умолчанию (""). Отображаемое приглашение принимает вид `prompt_text`, за которым следует `prompt_marker` ("> ").. |

```c
char * ic_readline ( const char * prompt_text )
```

Прочитайте вводимые пользователем данные, используя широкие возможности редактирования.

**Результат:** в heap выделяются входные данные в случае успеха, которые вызывающей стороной должны быть `free`d.
Возвращает NULL в случае ошибки или если пользователь нажал ctrl+d или ctrl+c.

Если стандартный ввод (`stdin`) не имеет возможности редактирования (например, тупой терминал (например, `TERM`=`dumb`), , работающий в отладочной программе, канале или перенаправленном файле и т. д.), ввод считывается непосредственно из input stream до следующей строки без возможности редактирования.
См. также `ic_set_prompt_marker`(), `ic_style_def`().

см.: ic_set_prompt_marker(), ic_style_def()

**Форма вызова [`ic_readline`](../ui.lm2#L9909):**

```lm2
ui\terminal\isocline\ic_readline(input_prompt_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)


<a id="method-capi_3452f8f3be11817e"></a>
## `ic_readline_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_text` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `completer` | `@c.ic_completer_fun_t` | — |
| `completer_arg` | `@` | — |
| `highlighter` | `@c.ic_highlight_fun_t` | — |
| `highlighter_arg` | `@` | — |

```c
char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )
```

------------------------------------------------------------ Линия чтения с временным заполнителем и маркером -------------------------------------------------------------

**Native result:** `char *`.

**Форма вызова [`ic_readline_ex`](../ui.lm2#L10254):**

```lm2
ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)


<a id="method-capi_3393fa33dc42a126"></a>
## `ic_set_default_completer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `completer` | `@c.ic_completer_fun_t` | function завершения |
| `arg` | `@` | argument передается в `completer.`. Может быть только одна function завершения по умолчанию, ее повторная установка отключает предыдущую. Первоначальный комплектатор использует `ic_complete_filename`. |

```c
void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )
```

Установите обработчик завершения по умолчанию.

**Native result:** `void`.

**Форма вызова [`ic_set_default_completer`](../ui.lm2#L10267):**

```lm2
ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)


<a id="method-capi_8d62eb5031ab95ec"></a>
## `ic_set_default_highlighter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `highlighter` | `@c.ic_highlight_fun_t` | — |
| `arg` | `@` | — |

```c
void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )
```

Установите подсветку синтаксиса. Может быть только одна function выделения, повторная установка которой отключает предыдущую.

**Native result:** `void`.

**Форма вызова [`ic_set_default_highlighter`](../ui.lm2#L10459):**

```lm2
ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)


<a id="method-capi_92c9323cfd89adde"></a>
## `ic_set_hint_delay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delay_ms` | `c.long` | — |

```c
long ic_set_hint_delay ( long delay_ms )
```

Установите задержку в миллисекундах перед отображением подсказки. Может быть нулевым. (500 мс по умолчанию).

**Native result:** `long`.

**Форма вызова [`ic_set_hint_delay`](../ui.lm2#L10023):**

```lm2
ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)


<a id="method-capi_614d49baf463b821"></a>
## `ic_set_history`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `max_entries` | `c.long` | — |

```c
void ic_set_history ( const char * fname , long max_entries )
```

**Native result:** `void`.

**Форма вызова [`ic_set_history`](../ui.lm2#L10072):**

```lm2
ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a50a297a2d4013fe"></a>
## `ic_set_insertion_braces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `brace_pairs` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_set_insertion_braces ( const char * brace_pairs )
```

Установите соответствующие пары скобок для автоматической вставки. Передайте `NULL` для `()[]{}\"\"''` по умолчанию.

**Native result:** `void`.

**Форма вызова [`ic_set_insertion_braces`](../ui.lm2#L9859):**

```lm2
ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)


<a id="method-capi_80a212c5dc28c113"></a>
## `ic_set_matching_braces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `brace_pairs` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_set_matching_braces ( const char * brace_pairs )
```

Установите соответствующие пары скобок. Передайте `NULL` для `"()[]{}"` по умолчанию.

**Native result:** `void`.

**Форма вызова [`ic_set_matching_braces`](../ui.lm2#L9865):**

```lm2
ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)


<a id="method-capi_d8d999215646486a"></a>
## `ic_set_prompt_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_marker` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `continuation_prompt_marker` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )
```

**Native result:** `void`.

**Форма вызова [`ic_set_prompt_marker`](../ui.lm2#L9893):**

```lm2
ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c5fcf7acf42bfcd"></a>
## `ic_set_tty_esc_delay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_delay_ms` | `c.long` | — |
| `followup_delay_ms` | `c.long` | — |

```c
void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )
```

Установите задержку в миллисекундах для чтения escape-последовательностей, чтобы отличить одиночный ESC от начала escape-последовательности. По умолчанию установлено значение 100 мс и 10 мс, но оно может быть увеличено при работе с очень медленными терминалами.

**Native result:** `void`.

**Форма вызова [`ic_set_tty_esc_delay`](../ui.lm2#L10035):**

```lm2
ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)


<a id="method-capi_687d1351069a49c0"></a>
## `ic_starts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `prefix` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
bool ic_starts_with ( const char * s , const char * prefix )
```

Удобство: string `s` начинается с заданного `prefix`?

------------------------------------------------------------- Сопоставление string
-------------------------------------------------------------

**Native result:** `bool`.

**Форма вызова [`ic_starts_with`](../ui.lm2#L9928):**

```lm2
ui\terminal\isocline\ic_starts_with(input_s input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455) · [isocline.h:456](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)


<a id="method-capi_5c9430ea973b3a65"></a>
## `ic_stop_completing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `c.lmx_text_hash_extra_isocline_readonly_ic_completion_env_t_bcb1876fa4` | — |

```c
bool ic_stop_completing ( const ic_completion_env_t * cenv )
```

Достаточно ли у нас уже завершенных проектов и стоит ли нам возвращаться, если это возможно? (для улучшения задержки)

**Native result:** `bool`.

**Форма вызова [`ic_stop_completing`](../ui.lm2#L10002):**

```lm2
ui\terminal\isocline\ic_stop_completing(input_cenv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)


<a id="method-capi_cbe84f70431e3246"></a>
## `ic_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
const char * ic_strdup ( const char * s )
```

Дублируйте string, используя текущий memory allocator.

**Native result:** `const char *`.

**Форма вызова [`ic_strdup`](../ui.lm2#L9938):**

```lm2
ui\terminal\isocline\ic_strdup(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)


<a id="method-capi_38e0ba10921e93bd"></a>
## `ic_style_close`

### Аргументы

Без аргументов.

```c
void ic_style_close ( void )
```

Покончить с глобальным стилем.

**Native result:** `void`.

**Форма вызова [`ic_style_close`](../ui.lm2#L10516):**

```lm2
ui\terminal\isocline\ic_style_close()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)


<a id="method-capi_5f3f2441b053e3a5"></a>
## `ic_style_def`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style_name` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | Название стиля. |
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | string `fmt` является содержимым тега и может содержать другие стили. Это очень полезно для оформления вывода программы путем назначения стандартных стилей, таких как `em` или `warning` и т. д. |

```c
void ic_style_def ( const char * style_name , const char * fmt )
```

Определите или переопределите стиль.

**Native result:** `void`.

**Форма вызова [`ic_style_def`](../ui.lm2#L9976):**

```lm2
ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)


<a id="method-capi_b111cd99f579832a"></a>
## `ic_style_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_style_open ( const char * fmt )
```

Запустите глобальный стиль, который сбрасывается только при вызове соответствующего ic_style_close().

**Native result:** `void`.

**Форма вызова [`ic_style_open`](../ui.lm2#L9883):**

```lm2
ui\terminal\isocline\ic_style_open(input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)


<a id="method-capi_28cc46224cff211a"></a>
## `ic_term_bold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
void ic_term_bold ( bool enable )
```

Установите атрибут текста полужирным шрифтом.

**Native result:** `void`.

**Форма вызова [`ic_term_bold`](../ui.lm2#L9831):**

```lm2
ui\terminal\isocline\ic_term_bold(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)


<a id="method-capi_3006fe08e240fc02"></a>
## `ic_term_color_ansi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `foreground` | `c.bool` | — |
| `color` | `int` | — |

```c
void ic_term_color_ansi ( bool foreground , int color )
```

Установите для атрибута текста index цветовой палитры ansi между 0 и 255 (или 256 для цвета ANSI "default" ). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

**Native result:** `void`.

**Форма вызова [`ic_term_color_ansi`](../ui.lm2#L10061):**

```lm2
ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)


<a id="method-capi_e466eb5c034acf7b"></a>
## `ic_term_color_rgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `foreground` | `c.bool` | — |
| `color` | `c.uint32_t` | — |

```c
void ic_term_color_rgb ( bool foreground , uint32_t color )
```

Установите текстовый атрибут на цвет 24-bit RGB (между `0x000000` и `0xFFFFFF`). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

**Native result:** `void`.

**Форма вызова [`ic_term_color_rgb`](../ui.lm2#L10048):**

```lm2
ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)


<a id="method-capi_e446d263db9c2f4d"></a>
## `ic_term_done`

### Аргументы

Без аргументов.

```c
void ic_term_done ( void )
```

Вызовите это, когда закончите с function терминала.

**Native result:** `void`.

**Форма вызова [`ic_term_done`](../ui.lm2#L10522):**

```lm2
ui\terminal\isocline\ic_term_done()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)


<a id="method-capi_a173d8b3151bc214"></a>
## `ic_term_flush`

### Аргументы

Без аргументов.

```c
void ic_term_flush ( void )
```

Промойте выход терминала. (также происходит автоматически с символами новой строки ('\n')).

**Native result:** `void`.

**Форма вызова [`ic_term_flush`](../ui.lm2#L10528):**

```lm2
ui\terminal\isocline\ic_term_flush()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)


<a id="method-capi_fbf6ed1ab4f53088"></a>
## `ic_term_get_color_bits`

### Аргументы

Без аргументов.

```c
int ic_term_get_color_bits ( void )
```

Получите палитру, используемую терминалом: обычно она инициализируется из переменной среды COLORTERM. Возможные значения COLORTERM для каждой палитры указаны в скобках.

- 1: монохромный terminal (`monochrome`)
- 3: старый ANSI terminal с 8 цветами; bold используется для ярких цветов (`8color`/`3bit`)
- 4: обычный ANSI terminal с 16 цветами.     (`16color`/`4bit`)
- 8: terminal с палитрой ANSI из 256 цветов.     (`256color`/`8bit`)
- 24: true-color terminal с полным набором RGB цветов. (`truecolor`/`24bit`/`direct`)

**Native result:** `int`.

**Форма вызова [`ic_term_get_color_bits`](../ui.lm2#L10495):**

```lm2
ui\terminal\isocline\ic_term_get_color_bits()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)


<a id="method-capi_3957c08faa95c2f2"></a>
## `ic_term_init`

### Аргументы

Без аргументов.

```c
void ic_term_init ( void )
```

------------------------------------------------------------ Терминал -------------------------------------------------------------

**Native result:** `void`.

**Форма вызова [`ic_term_init`](../ui.lm2#L10535):**

```lm2
ui\terminal\isocline\ic_term_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)


<a id="method-capi_29f3f8112c79c04e"></a>
## `ic_term_italic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
void ic_term_italic ( bool enable )
```

Установите для атрибута текста курсив.

**Native result:** `void`.

**Форма вызова [`ic_term_italic`](../ui.lm2#L9837):**

```lm2
ui\terminal\isocline\ic_term_italic(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)


<a id="method-capi_fd31b148a34a0d13"></a>
## `ic_term_reset`

### Аргументы

Без аргументов.

```c
void ic_term_reset ( void )
```

Сбросьте атрибуты текста.

**Native result:** `void`.

**Форма вызова [`ic_term_reset`](../ui.lm2#L10541):**

```lm2
ui\terminal\isocline\ic_term_reset()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)


<a id="method-capi_e1e6569a5de43718"></a>
## `ic_term_reverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
void ic_term_reverse ( bool enable )
```

Установите текстовый атрибут для обратного видео.

**Native result:** `void`.

**Форма вызова [`ic_term_reverse`](../ui.lm2#L9843):**

```lm2
ui\terminal\isocline\ic_term_reverse(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)


<a id="method-capi_9f547aee30db0611"></a>
## `ic_term_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_term_style ( const char * style )
```

Установите атрибуты текста из стиля.

**Native result:** `void`.

**Форма вызова [`ic_term_style`](../ui.lm2#L9985):**

```lm2
ui\terminal\isocline\ic_term_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)


<a id="method-capi_726446a333202550"></a>
## `ic_term_underline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `c.bool` | — |

```c
void ic_term_underline ( bool enable )
```

Установите для атрибута текста значение подчеркивания.

**Native result:** `void`.

**Форма вызова [`ic_term_underline`](../ui.lm2#L9849):**

```lm2
ui\terminal\isocline\ic_term_underline(input_enable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)


<a id="method-capi_642ef950c2bf7970"></a>
## `ic_term_vwritef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `args` | `c.va_list` | — |

```c
void ic_term_vwritef ( const char * fmt , va_list args )
```

Запишите форматированную string в консоль.

**Native result:** `void`.

**Форма вызова [`ic_term_vwritef`](../ui.lm2#L10227):**

```lm2
ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)


<a id="method-capi_4b36eaa0e0460bc7"></a>
## `ic_term_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_term_write ( const char * s )
```

Запишите string в консоль (и обработайте escape-последовательности CSI).

**Native result:** `void`.

**Форма вызова [`ic_term_write`](../ui.lm2#L9958):**

```lm2
ui\terminal\isocline\ic_term_write(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)


<a id="method-capi_e01127a75d27b729"></a>
## `ic_term_writef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void ic_term_writef ( const char * fmt , ... )
```

Запишите форматированную string в консоль. (и обрабатывать escape-последовательности CSI)

**Native result:** `void`.

**Форма вызова `ic_term_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)


<a id="method-capi_1e4f6762a2e26e9d"></a>
## `ic_term_writeln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |

```c
void ic_term_writeln ( const char * s )
```

Напишите string в консоль и завершите ее новой string (и обработайте escape-последовательности CSI).

**Native result:** `void`.

**Форма вызова [`ic_term_writeln`](../ui.lm2#L9964):**

```lm2
ui\terminal\isocline\ic_term_writeln(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)


<a id="method-capi_204c76298c197590"></a>
## `ic_vprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `c.lmx_text_hash_extra_isocline_readonly_char_0bb453ed32` | — |
| `args` | `c.va_list` | — |

```c
void ic_vprintf ( const char * fmt , va_list args )
```

Печать в формате с разметкой bbcode.

**Native result:** `void`.

см.: ic_print

**Форма вызова [`ic_vprintf`](../ui.lm2#L10234):**

```lm2
ui\terminal\isocline\ic_vprintf(input_fmt input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)
