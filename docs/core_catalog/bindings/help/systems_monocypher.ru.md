# systems:monocypher — справка по методам

Закреплённая версия исходников: `4.0.3`. Лицензия: BSD-2-Clause OR CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_65d0083669bd7a23"></a>
## `crypto_aead_init_djb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const_uint8_t_array_8_parameter` | 8-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе. † |

```c
void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_djb`](../crypto.lm2#L27227):**

```lm2
crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2915)

Источник: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)


<a id="method-capi_9d25129663d315e5"></a>
## `crypto_aead_init_ietf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const_uint8_t_array_12_parameter` | 12-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе. † |

```c
void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_ietf`](../crypto.lm2#L27240):**

```lm2
crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2923)

Источник: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)


<a id="method-capi_9651e5e3be7c7a79"></a>
## `crypto_aead_init_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |

```c
void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_x`](../crypto.lm2#L27214):**

```lm2
crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2907)

Источник: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)


<a id="method-capi_227491c20a823ef3"></a>
## `crypto_aead_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Буфер для записи байтов зашифрованного сообщения. † |
| `mac` | `uint8_t_array_16_parameter` | Буфер для записи 16-байтного кода аутентификации сообщения. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |
| `ad` | `const_uint8_t_ptr` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `plain_text` | `const_uint8_t_ptr` | Исходные байты сообщения для шифрования и аутентификации. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

```c
void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_lock`](../crypto.lm2#L27650):**

```lm2
crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2963)

Источник: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_lock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)


<a id="method-capi_0316a740b1025af2"></a>
## `crypto_aead_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `plain_text` | `@uint8_t` | Буфер для записи расшифрованных байтов сообщения при успешной проверке подлинности. † |
| `mac` | `const_uint8_t_array_16_parameter` | Переданный 16-байтный код аутентификации, сверяемый с сообщением. † |
| `ad` | `const_uint8_t_ptr` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `cipher_text` | `const_uint8_t_ptr` | Байты зашифрованного сообщения для проверки подлинности и расшифрования. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

**Тип результата LMX:** `int`.

```c
int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_aead_read`](../crypto.lm2#L27262):**

```lm2
crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2944)

Источник: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_read](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)


<a id="method-capi_7adfb907ea5532f1"></a>
## `crypto_aead_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_text` | `@uint8_t` | Буфер для записи расшифрованных байтов сообщения при успешной проверке подлинности. † |
| `mac` | `const_uint8_t_array_16_parameter` | Переданный 16-байтный код аутентификации, сверяемый с сообщением. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |
| `ad` | `const_uint8_t_ptr` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `cipher_text` | `const_uint8_t_ptr` | Байты зашифрованного сообщения для проверки подлинности и расшифрования. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

**Тип результата LMX:** `int`.

```c
int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_aead_unlock`](../crypto.lm2#L27452):**

```lm2
crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2974)

Источник: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_unlock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)


<a id="method-capi_8a83be9eb1a02676"></a>
## `crypto_aead_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `cipher_text` | `@uint8_t` | Буфер для записи байтов зашифрованного сообщения. † |
| `mac` | `uint8_t_array_16_parameter` | Буфер для записи 16-байтного кода аутентификации сообщения. † |
| `ad` | `const_uint8_t_ptr` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `plain_text` | `const_uint8_t_ptr` | Исходные байты сообщения для шифрования и аутентификации. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

```c
void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_write`](../crypto.lm2#L27283):**

```lm2
crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2931)

Источник: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_write](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)


<a id="method-capi_008a874a61beec3d"></a>
## `crypto_argon2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@uint8_t` | Буфер для записи байтов ключа, полученного из пароля. † |
| `hash_size` | `uint32_t` | Длина или размер данных, на которые ссылается `hash`. † |
| `work_area` | `@` | Рабочая память для блоков Argon2, предоставленная вызывающим кодом в соответствии с настроенным расходом памяти. † |
| `config` | `crypto_argon2_config` | Вариант Argon2, число блоков памяти, число проходов и число полос параллелизма. † |
| `inputs` | `crypto_argon2_inputs` | Байтовые последовательности пароля и соли вместе с их длинами. † |
| `extras` | `crypto_argon2_extras` | Дополнительный секретный ключ и связанные данные вместе с их длинами в байтах. † |

```c
void crypto_argon2 ( uint8_t * hash , uint32_t hash_size , void * work_area , crypto_argon2_config config , crypto_argon2_inputs inputs , crypto_argon2_extras extras )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_argon2`](../crypto.lm2#L27627):**

```lm2
crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-749)

Источник: [monocypher.h:181](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_argon2](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)


<a id="method-capi_5e60129d361b6c2e"></a>
## `crypto_blake2b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@uint8_t` | Буфер для записи хеша BLAKE2b выбранной длины. † |
| `hash_size` | `size_t` | Длина или размер данных, на которые ссылается `hash`. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b`](../crypto.lm2#L27548):**

```lm2
crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-650)

Источник: [monocypher.h:126](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)


<a id="method-capi_c2e3c77fe7175bf2"></a>
## `crypto_blake2b_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `hash` | `@uint8_t` | Буфер для записи хеша BLAKE2b выбранной длины. † |

```c
void crypto_blake2b_final ( crypto_blake2b_ctx * ctx , uint8_t * hash )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_final`](../crypto.lm2#L27307):**

```lm2
crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-628)

Источник: [monocypher.h:149](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)


<a id="method-capi_de7d476f373255e6"></a>
## `crypto_blake2b_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `hash_size` | `size_t` | Требуемая длина хеша BLAKE2b в байтах. † |

```c
void crypto_blake2b_init ( crypto_blake2b_ctx * ctx , size_t hash_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_init`](../crypto.lm2#L27318):**

```lm2
crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-555)

Источник: [monocypher.h:144](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)


<a id="method-capi_8951e2d212bfaa25"></a>
## `crypto_blake2b_keyed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@uint8_t` | Буфер для записи хеша BLAKE2b выбранной длины. † |
| `hash_size` | `size_t` | Длина или размер данных, на которые ссылается `hash`. † |
| `key` | `const_uint8_t_ptr` | Байты секретного ключа для вычисления BLAKE2b с ключом. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_keyed`](../crypto.lm2#L27590):**

```lm2
crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-640)

Источник: [monocypher.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b_keyed](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)


<a id="method-capi_e88c50881d8249e9"></a>
## `crypto_blake2b_keyed_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `hash_size` | `size_t` | Требуемая длина хеша BLAKE2b в байтах. † |
| `key` | `const_uint8_t_ptr` | Байты секретного ключа для вычисления BLAKE2b с ключом. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

```c
void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_keyed_init`](../crypto.lm2#L27333):**

```lm2
crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-531)

Источник: [monocypher.h:145](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b_keyed_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)


<a id="method-capi_4e926c77875958ce"></a>
## `crypto_blake2b_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_update`](../crypto.lm2#L27296):**

```lm2
crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-560)

Источник: [monocypher.h:147](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_blake2b_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)


<a id="method-capi_de3740ee022f0358"></a>
## `crypto_chacha20_djb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const_uint8_t_ptr` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const_uint8_t_array_32_parameter` | Читаемый secret key 32-byte. |
| `nonce` | `const_uint8_t_array_8_parameter` | Читаемый 8-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )
```

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 8-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова [`crypto_chacha20_djb`](../crypto.lm2#L27506):**

```lm2
crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220)

Источник: [monocypher.c:220](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L220) · [monocypher.h:256](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256) · [monocypher.h:254](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L254)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_chacha20_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256)


<a id="method-capi_3ad2ad99796abd31"></a>
## `crypto_chacha20_h`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `uint8_t_array_32_parameter` | Доступный для записи 32-байтовый адрес назначения. |
| `key` | `const_uint8_t_array_32_parameter` | Читаемый 32-байтовый ключ. |
| `in` | `const_uint8_t_array_16_parameter` | Читаемый входной byte 16, используемый в исходном состоянии ChaCha20. |

```c
void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )
```

HChaCha20 получает выходной byte 32 из байтового ключа 32 и входного byte 16. Реализация XChaCha20 использует его для получения подраздела перед вызовом ChaCha20.

**Результат:** Нет return value C; результат записывается в out.

Это специализированная конструкция, а не хеш общего назначения. См. [официальный раздел использования HChaCha20](https://monocypher.org/manual/chacha20), чтобы узнать об использовании по назначению.

**Форма вызова [`crypto_chacha20_h`](../crypto.lm2#L27806):**

```lm2
crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.c:205](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L205) · [monocypher.h:250](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_chacha20_h](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250)


<a id="method-capi_bfa8ba0694e99bdb"></a>
## `crypto_chacha20_ietf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const_uint8_t_ptr` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const_uint8_t_array_32_parameter` | Читаемый secret key 32-byte. |
| `nonce` | `const_uint8_t_array_12_parameter` | Читаемый 12-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint32_t` | Начальный index блока 64, представленный uint32_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )
```

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 12-byte и счетчик блоков 32-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова [`crypto_chacha20_ietf`](../crypto.lm2#L27479):**

```lm2
crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279)

Источник: [monocypher.c:279](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L279) · [monocypher.h:262](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_chacha20_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)


<a id="method-capi_013c815f79d9dcfb"></a>
## `crypto_chacha20_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const_uint8_t_ptr` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const_uint8_t_array_32_parameter` | Читаемый secret key 32-byte. |
| `nonce` | `const_uint8_t_array_24_parameter` | Читаемый 24-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )
```

XChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 24-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова [`crypto_chacha20_x`](../crypto.lm2#L27533):**

```lm2
crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288)

Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.h:268](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_chacha20_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)


<a id="method-capi_6149a30314b9161b"></a>
## `crypto_ed25519_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const_uint8_t_array_32_parameter` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message` | `const_uint8_t_ptr` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `int`.

```c
int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_ed25519_check`](../crypto.lm2#L27182):**

```lm2
crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-475)

Источник: [monocypher-ed25519.h:124](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)


<a id="method-capi_4b0dd7136ba9083e"></a>
## `crypto_ed25519_key_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secret_key` | `uint8_t_array_64_parameter` | Буфер для записи созданного 64-байтного представления секретного ключа подписи. † |
| `public_key` | `uint8_t_array_32_parameter` | Буфер для записи созданного 32-байтного открытого ключа подписи. † |
| `seed` | `uint8_t_array_32_parameter` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_key_pair`](../crypto.lm2#L27911):**

```lm2
crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-417)

Источник: [monocypher-ed25519.h:118](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)


<a id="method-capi_a78da4aa22380e2d"></a>
## `crypto_ed25519_ph_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const_uint8_t_array_32_parameter` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message_hash` | `const_uint8_t_array_64_parameter` | Заранее вычисленный 64-байтный хеш SHA-512 сообщения для варианта подписи с предварительным хешированием. † |

**Тип результата LMX:** `int`.

```c
int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_ed25519_ph_check`](../crypto.lm2#L27152):**

```lm2
crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-492)

Источник: [monocypher-ed25519.h:132](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_ph_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)


<a id="method-capi_a587bd3d7d067776"></a>
## `crypto_ed25519_ph_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message_hash` | `const_uint8_t_array_64_parameter` | Заранее вычисленный 64-байтный хеш SHA-512 сообщения для варианта подписи с предварительным хешированием. † |

```c
void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )
```

Варианты предварительного хеширования

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_ph_sign`](../crypto.lm2#L27868):**

```lm2
crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-485)

Источник: [monocypher-ed25519.h:128](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L128) · [monocypher-ed25519.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_ph_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)


<a id="method-capi_01844052d53afd94"></a>
## `crypto_ed25519_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message` | `const_uint8_t_ptr` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_sign`](../crypto.lm2#L27846):**

```lm2
crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-469)

Источник: [monocypher-ed25519.h:121](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)


<a id="method-capi_b2fea0e053aea5d6"></a>
## `crypto_eddsa_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const_uint8_t_array_32_parameter` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message` | `const_uint8_t_ptr` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `int`.

```c
int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_eddsa_check`](../crypto.lm2#L27190):**

```lm2
crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2363)

Источник: [monocypher.h:225](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)


<a id="method-capi_dae24583143a317a"></a>
## `crypto_eddsa_check_equation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const_uint8_t_array_32_parameter` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `h_ram` | `const_uint8_t_array_32_parameter` | Приведённый 32-байтный скаляр проверки, полученный из компоненты подписи, открытого ключа и сообщения. † |

**Тип результата LMX:** `int`.

```c
int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_eddsa_check_equation`](../crypto.lm2#L27166):**

```lm2
crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2000)

Источник: [monocypher.h:240](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_check_equation](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)


<a id="method-capi_8b14b575f514e503"></a>
## `crypto_eddsa_key_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secret_key` | `uint8_t_array_64_parameter` | Буфер для записи созданного 64-байтного представления секретного ключа подписи. † |
| `public_key` | `uint8_t_array_32_parameter` | Буфер для записи созданного 32-байтного открытого ключа подписи. † |
| `seed` | `uint8_t_array_32_parameter` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_key_pair`](../crypto.lm2#L27918):**

```lm2
crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2248)

Источник: [monocypher.h:219](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)


<a id="method-capi_00f4586875e3d90b"></a>
## `crypto_eddsa_mul_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t_array_32_parameter` | Буфер для скаляра (a × b + c), приведённого по модулю порядка группы. † |
| `a` | `const_uint8_t_array_32_parameter` | Один из двух входных скалярных множителей в выражении (a × b + c). † |
| `b` | `const_uint8_t_array_32_parameter` | Один из двух входных скалярных множителей в выражении (a × b + c). † |
| `c` | `const_uint8_t_array_32_parameter` | Входной скаляр, добавляемый к произведению a × b перед приведением. † |

```c
void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_mul_add`](../crypto.lm2#L27790):**

```lm2
crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1699)

Источник: [monocypher.h:235](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_mul_add](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)


<a id="method-capi_4be0922f97fad5d2"></a>
## `crypto_eddsa_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reduced` | `uint8_t_array_32_parameter` | Буфер для 32-байтного скаляра с младшими байтами вперёд, приведённого по модулю порядка группы. † |
| `expanded` | `const_uint8_t_array_64_parameter` | Входное 64-байтное целое с младшими байтами вперёд для приведения по модулю порядка группы. † |

```c
void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_reduce`](../crypto.lm2#L27831):**

```lm2
crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:1690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1690)

Источник: [monocypher.h:234](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_reduce](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)


<a id="method-capi_b08c4fc83c8e243d"></a>
## `crypto_eddsa_scalarbase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `uint8_t_array_32_parameter` | Буфер для закодированной точки кривой, полученной умножением базовой точки на scalar. † |
| `scalar` | `const_uint8_t_array_32_parameter` | 32-байтный скалярный множитель базовой точки кривой. † |

```c
void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_scalarbase`](../crypto.lm2#L27726):**

```lm2
crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2240)

Источник: [monocypher.h:239](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_scalarbase](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)


<a id="method-capi_b38ee4947a17e7c4"></a>
## `crypto_eddsa_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message` | `const_uint8_t_ptr` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_sign`](../crypto.lm2#L27854):**

```lm2
crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2335)

Источник: [monocypher.h:222](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)


<a id="method-capi_1a96c4d4019746d8"></a>
## `crypto_eddsa_to_x25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x25519` | `uint8_t_array_32_parameter` | Буфер для открытого ключа, преобразованного в представление кривой X25519. † |
| `eddsa` | `const_uint8_t_array_32_parameter` | Закодированный открытый ключ EdDSA для преобразования в X25519. † |

```c
void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )
```

Конвертация в X25519

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_to_x25519`](../crypto.lm2#L27748):**

```lm2
crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2374)

Источник: [monocypher.h:229](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L229) · [monocypher.h:230](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_to_x25519](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)


<a id="method-capi_afb124e58d90502c"></a>
## `crypto_eddsa_trim_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `uint8_t_array_32_parameter` | Буфер для скаляра после установки и очистки битов по правилам EdDSA. † |
| `in` | `const_uint8_t_array_32_parameter` | Входные байты скаляра, к которым применяются правила установки и очистки битов EdDSA. † |

```c
void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )
```

Строительные блоки EdDSA

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_trim_scalar`](../crypto.lm2#L27699):**

```lm2
crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1501)

Источник: [monocypher.h:232](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L232) · [monocypher.h:233](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_trim_scalar](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)


<a id="method-capi_cce8dc061933a130"></a>
## `crypto_elligator_key_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hidden` | `uint8_t_array_32_parameter` | Буфер для 32-байтного представителя Elligator открытой точки кривой. † |
| `secret_key` | `uint8_t_array_32_parameter` | Буфер для 32-байтного секретного скаляра, соответствующего скрытому представлению открытого ключа. † |
| `seed` | `uint8_t_array_32_parameter` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )
```

Простое в использовании создание key pair

**Нативный результат:** `void`.

**Форма вызова [`crypto_elligator_key_pair`](../crypto.lm2#L27942):**

```lm2
crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2746)

Источник: [monocypher.h:313](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L313) · [monocypher.h:314](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)


<a id="method-capi_df3d146475a350d5"></a>
## `crypto_elligator_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curve` | `uint8_t_array_32_parameter` | Буфер для закодированной точки кривой, полученной из скрытого представителя. † |
| `hidden` | `const_uint8_t_array_32_parameter` | 32-байтный представитель Elligator для отображения в точку кривой. † |

```c
void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_elligator_map`](../crypto.lm2#L27677):**

```lm2
crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2655)

Источник: [monocypher.h:309](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_map](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)


<a id="method-capi_96bd24b8a048b54f"></a>
## `crypto_elligator_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hidden` | `uint8_t_array_32_parameter` | Буфер для 32-байтного представителя Elligator открытой точки кривой. † |
| `curve` | `const_uint8_t_array_32_parameter` | Закодированная точка кривой, для которой ищется представитель Elligator. † |
| `tweak` | `uint8_t` | Биты выбора обратного представителя и двух дополнительных битов его кодирования. † |

**Тип результата LMX:** `int`.

```c
int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_elligator_rev`](../crypto.lm2#L27820):**

```lm2
crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2715)

Источник: [monocypher.h:310](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_rev](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)


<a id="method-capi_e42d998e7a39d1a6"></a>
## `crypto_poly1305`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mac` | `uint8_t_array_16_parameter` | Буфер для записи 16-байтного кода аутентификации сообщения Poly1305. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный одноразовый ключ аутентификации Poly1305. † |

```c
void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )
```

Поли 1305 ---------

Это *одноразовый* аутентификатор.
Раскрытие Mac открывает ключ.
См. crypto_lock() о том, как правильно его использовать.

Прямой интерфейс

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305`](../crypto.lm2#L27666):**

```lm2
crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-443)

Источник: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)


<a id="method-capi_3d051ae3f26dc6ff"></a>
## `crypto_poly1305_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `mac` | `uint8_t_array_16_parameter` | Буфер для записи 16-байтного кода аутентификации сообщения Poly1305. † |

```c
void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_final`](../crypto.lm2#L27368):**

```lm2
crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-414)

Источник: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)


<a id="method-capi_b62de33bdd3f09f5"></a>
## `crypto_poly1305_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-байтный одноразовый ключ аутентификации Poly1305. † |

```c
void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_init`](../crypto.lm2#L27344):**

```lm2
crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-367)

Источник: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)


<a id="method-capi_1d5b01688ef6eb2c"></a>
## `crypto_poly1305_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_update`](../crypto.lm2#L27357):**

```lm2
crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-378)

Источник: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)


<a id="method-capi_e861f9254ba496e9"></a>
## `crypto_sha512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтного хеша SHA-512. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512`](../crypto.lm2#L27881):**

```lm2
crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-304)

Источник: [monocypher-ed25519.h:90](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)


<a id="method-capi_a027cc20a641bf6a"></a>
## `crypto_sha512_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |
| `hash` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтного хеша SHA-512. † |

```c
void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_final`](../crypto.lm2#L27392):**

```lm2
crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-275)

Источник: [monocypher-ed25519.h:89](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)


<a id="method-capi_878bb623edff5862"></a>
## `crypto_sha512_hkdf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `okm` | `@uint8_t` | Буфер для записи полученного выходного ключевого материала. † |
| `okm_size` | `size_t` | Длина или размер данных, на которые ссылается `okm`. † |
| `ikm` | `const_uint8_t_ptr` | Входной ключевой материал, из которого HKDF извлекает псевдослучайный ключ. † |
| `ikm_size` | `size_t` | Длина или размер данных, на которые ссылается `ikm`. † |
| `salt` | `const_uint8_t_ptr` | Байты соли, используемые на этапе извлечения HKDF. † |
| `salt_size` | `size_t` | Длина или размер данных, на которые ссылается `salt`. † |
| `info` | `const_uint8_t_ptr` | Байты контекста приложения, различающие назначения получаемых ключей. † |
| `info_size` | `size_t` | Длина или размер данных, на которые ссылается `info`. † |

```c
void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hkdf`](../crypto.lm2#L27571):**

```lm2
crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-399)

Источник: [monocypher-ed25519.h:109](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: monocypher: crypto_sha512_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)


<a id="method-capi_69de428f899daf0e"></a>
## `crypto_sha512_hkdf_expand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `okm` | `@uint8_t` | Буфер для записи полученного выходного ключевого материала. † |
| `okm_size` | `size_t` | Длина или размер данных, на которые ссылается `okm`. † |
| `prk` | `const_uint8_t_ptr` | Псевдослучайный ключ, полученный на этапе извлечения HKDF. † |
| `prk_size` | `size_t` | Длина или размер данных, на которые ссылается `prk`. † |
| `info` | `const_uint8_t_ptr` | Байты контекста приложения, различающие назначения получаемых ключей. † |
| `info_size` | `size_t` | Длина или размер данных, на которые ссылается `info`. † |

```c
void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hkdf_expand`](../crypto.lm2#L27608):**

```lm2
crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-366)

Источник: [monocypher-ed25519.h:106](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: monocypher: crypto_sha512_hkdf_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)


<a id="method-capi_cf86fd4fb260b8f1"></a>
## `crypto_sha512_hmac`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hmac` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтного кода аутентификации HMAC-SHA-512. † |
| `key` | `const_uint8_t_ptr` | Байты секретного ключа, используемого HMAC-SHA-512. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac`](../crypto.lm2#L27898):**

```lm2
crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-354)

Источник: [monocypher-ed25519.h:100](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)


<a id="method-capi_05e5221c2744eeae"></a>
## `crypto_sha512_hmac_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `hmac` | `uint8_t_array_64_parameter` | Буфер для записи 64-байтного кода аутентификации HMAC-SHA-512. † |

```c
void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_final`](../crypto.lm2#L27428):**

```lm2
crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-338)

Источник: [monocypher-ed25519.h:99](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)


<a id="method-capi_0feee801d7e96315"></a>
## `crypto_sha512_hmac_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `key` | `const_uint8_t_ptr` | Байты секретного ключа, используемого HMAC-SHA-512. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

```c
void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_init`](../crypto.lm2#L27405):**

```lm2
crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-315)

Источник: [monocypher-ed25519.h:95](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)


<a id="method-capi_9d7fec1b59857b41"></a>
## `crypto_sha512_hmac_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_update`](../crypto.lm2#L27417):**

```lm2
crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-332)

Источник: [monocypher-ed25519.h:97](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)


<a id="method-capi_485f062d722ec821"></a>
## `crypto_sha512_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |

```c
void crypto_sha512_init ( crypto_sha512_ctx * ctx )
```

SHA 512 -------

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_init`](../crypto.lm2#L27928):**

```lm2
crypto\monocypher\crypto_sha512_init(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-196)

Источник: [monocypher-ed25519.h:84](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L84) · [monocypher-ed25519.h:86](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)


<a id="method-capi_6533ea3b35cd76ef"></a>
## `crypto_sha512_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |
| `message` | `const_uint8_t_ptr` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_update`](../crypto.lm2#L27381):**

```lm2
crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher-ed25519.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-212)

Источник: [monocypher-ed25519.h:87](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)


<a id="method-capi_4413cc7f1b85b981"></a>
## `crypto_verify16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_uint8_t_array_16_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const_uint8_t_array_16_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify16`](../crypto.lm2#L27034):**

```lm2
crypto\monocypher\crypto_verify16(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-160)

Источник: [monocypher.h:70](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_verify16](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)


<a id="method-capi_b5bd910ce5815e10"></a>
## `crypto_verify32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_uint8_t_array_32_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const_uint8_t_array_32_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify32`](../crypto.lm2#L27046):**

```lm2
crypto\monocypher\crypto_verify32(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-161)

Источник: [monocypher.h:71](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_verify32](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)


<a id="method-capi_ef1a6a609a38235d"></a>
## `crypto_verify64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_uint8_t_array_64_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const_uint8_t_array_64_parameter` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify64`](../crypto.lm2#L27058):**

```lm2
crypto\monocypher\crypto_verify64(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-162)

Источник: [monocypher.h:72](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_verify64](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)


<a id="method-capi_77bf5443b313f4b8"></a>
## `crypto_wipe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secret` | `@` | Память с секретными байтами, которую требуется перезаписать. † |
| `size` | `size_t` | Число перезаписываемых байтов в области секретной памяти. † |

```c
void crypto_wipe ( void * secret , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_wipe`](../crypto.lm2#L27201):**

```lm2
crypto\monocypher\crypto_wipe(input_secret input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-164)

Источник: [monocypher.h:77](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_wipe](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)


<a id="method-capi_fcbcd438516c5b1d"></a>
## `crypto_x25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `raw_shared_secret` | `uint8_t_array_32_parameter` | Буфер для исходного 32-байтного общего значения кривой до получения из него ключа. † |
| `your_secret_key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный скаляр своего участника обмена. † |
| `their_public_key` | `const_uint8_t_array_32_parameter` | 32-байтная закодированная открытая точка кривой другого участника обмена. † |

```c
void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519`](../crypto.lm2#L27775):**

```lm2
crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1578)

Источник: [monocypher.h:194](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L194)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L194)


<a id="method-capi_1016e58fc612ff24"></a>
## `crypto_x25519_dirty_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `uint8_t_array_32_parameter` | Буфер для открытой точки кривой, подходящей для обратного отображения Elligator. † |
| `sk` | `const_uint8_t_array_32_parameter` | Секретный скаляр для вычисления открытого ключа, совместимого с Elligator. † |

```c
void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_dirty_fast`](../crypto.lm2#L27709):**

```lm2
crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2558)

Источник: [monocypher.h:212](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_dirty_fast](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L212)


<a id="method-capi_bff702dac6edc445"></a>
## `crypto_x25519_dirty_small`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `uint8_t_array_32_parameter` | Буфер для открытой точки кривой, подходящей для обратного отображения Elligator. † |
| `sk` | `const_uint8_t_array_32_parameter` | Секретный скаляр для вычисления открытого ключа, совместимого с Elligator. † |

```c
void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

"Dirty" версии x25519_public_key(). Используйте с crypto_elligator_rev(). Утечка bit 3 private key.

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_dirty_small`](../crypto.lm2#L27716):**

```lm2
crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2477)

Источник: [monocypher.h:208](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L208) · [monocypher.h:211](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L211)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_dirty_small](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L211)


<a id="method-capi_9b94762901977381"></a>
## `crypto_x25519_inverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blind_salt` | `uint8_t_array_32_parameter` | Буфер для точки кривой после скалярного деления на закрытый ключ. † |
| `private_key` | `const_uint8_t_array_32_parameter` | Секретный скаляр, обратный множитель которого применяется к точке кривой. † |
| `curve_point` | `const_uint8_t_array_32_parameter` | Закодированная точка кривой для деления на закрытый скаляр. † |

```c
void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )
```

скаляр "division" Используется для OPRF. Имейте в виду, что экспоненциальное ослепление менее безопасно, чем key exchange Диффи-Хеллмана.

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_inverse`](../crypto.lm2#L27763):**

```lm2
crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2822)

Источник: [monocypher.h:201](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L201) · [monocypher.h:204](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L204)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_inverse](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L204)


<a id="method-capi_ed05323c05397ef7"></a>
## `crypto_x25519_public_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `public_key` | `uint8_t_array_32_parameter` | Буфер для 32-байтного открытого ключа X25519, полученного из секретного скаляра. † |
| `secret_key` | `const_uint8_t_array_32_parameter` | 32-байтный секретный скаляр, из которого получается открытый ключ. † |

```c
void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )
```

key exchange (X-25519) ----------------------

Общие секреты не совсем случайны.
Хэшируйте их, чтобы получить фактический общий ключ.

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_public_key`](../crypto.lm2#L27737):**

```lm2
crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1589)

Источник: [monocypher.h:187](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L187) · [monocypher.h:192](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_public_key](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L192)


<a id="method-capi_5ded4ce4c812af2e"></a>
## `crypto_x25519_to_eddsa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `eddsa` | `uint8_t_array_32_parameter` | Буфер для открытого ключа, преобразованного в представление кривой EdDSA. † |
| `x25519` | `const_uint8_t_array_32_parameter` | Закодированный открытый ключ X25519 для преобразования в EdDSA. † |

```c
void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )
```

Преобразование в EdDSA

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_to_eddsa`](../crypto.lm2#L27688):**

```lm2
crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [monocypher.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2389)

Источник: [monocypher.h:198](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L198) · [monocypher.h:199](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_to_eddsa](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)
