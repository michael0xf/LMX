# systems:monocypher — справка по методам

Закреплённая версия исходников: `4.0.3`. Лицензия: BSD-2-Clause OR CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_65d0083669bd7a23"></a>
## `crypto_aead_init_djb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_aead_ctx *` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `nonce` | `const uint8_t [ 8 ]` | Параметр исходного C-объявления. |

```c
void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_init_djb(ctx := input_ctx; key := input_key; nonce := input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d25129663d315e5"></a>
## `crypto_aead_init_ietf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_aead_ctx *` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `nonce` | `const uint8_t [ 12 ]` | Параметр исходного C-объявления. |

```c
void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_init_ietf(ctx := input_ctx; key := input_key; nonce := input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9651e5e3be7c7a79"></a>
## `crypto_aead_init_x`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_aead_ctx *` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `nonce` | `const uint8_t [ 24 ]` | Параметр исходного C-объявления. |

```c
void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_init_x(ctx := input_ctx; key := input_key; nonce := input_nonce)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_227491c20a823ef3"></a>
## `crypto_aead_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cipher_text` | `uint8_t *` | Параметр исходного C-объявления. |
| `mac` | `uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `nonce` | `const uint8_t [ 24 ]` | Параметр исходного C-объявления. |
| `ad` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ad_size` | `size_t` | Параметр исходного C-объявления. |
| `plain_text` | `const uint8_t *` | Параметр исходного C-объявления. |
| `text_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_lock(cipher_text := input_cipher_text; mac := input_mac; key := input_key; nonce := input_nonce; ad := input_ad; ad_size := input_ad_size; plain_text := input_plain_text; text_size := input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0316a740b1025af2"></a>
## `crypto_aead_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_aead_ctx *` | Параметр исходного C-объявления. |
| `plain_text` | `uint8_t *` | Параметр исходного C-объявления. |
| `mac` | `const uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `ad` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ad_size` | `size_t` | Параметр исходного C-объявления. |
| `cipher_text` | `const uint8_t *` | Параметр исходного C-объявления. |
| `text_size` | `size_t` | Параметр исходного C-объявления. |

```c
int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_read(ctx := input_ctx; plain_text := input_plain_text; mac := input_mac; ad := input_ad; ad_size := input_ad_size; cipher_text := input_cipher_text; text_size := input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7adfb907ea5532f1"></a>
## `crypto_aead_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `plain_text` | `uint8_t *` | Параметр исходного C-объявления. |
| `mac` | `const uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `nonce` | `const uint8_t [ 24 ]` | Параметр исходного C-объявления. |
| `ad` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ad_size` | `size_t` | Параметр исходного C-объявления. |
| `cipher_text` | `const uint8_t *` | Параметр исходного C-объявления. |
| `text_size` | `size_t` | Параметр исходного C-объявления. |

```c
int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_unlock(plain_text := input_plain_text; mac := input_mac; key := input_key; nonce := input_nonce; ad := input_ad; ad_size := input_ad_size; cipher_text := input_cipher_text; text_size := input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a83be9eb1a02676"></a>
## `crypto_aead_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_aead_ctx *` | Параметр исходного C-объявления. |
| `cipher_text` | `uint8_t *` | Параметр исходного C-объявления. |
| `mac` | `uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `ad` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ad_size` | `size_t` | Параметр исходного C-объявления. |
| `plain_text` | `const uint8_t *` | Параметр исходного C-объявления. |
| `text_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_aead_write(ctx := input_ctx; cipher_text := input_cipher_text; mac := input_mac; ad := input_ad; ad_size := input_ad_size; plain_text := input_plain_text; text_size := input_text_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_008a874a61beec3d"></a>
## `crypto_argon2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hash` | `uint8_t *` | Параметр исходного C-объявления. |
| `hash_size` | `uint32_t` | Параметр исходного C-объявления. |
| `work_area` | `void *` | Параметр исходного C-объявления. |
| `config` | `crypto_argon2_config` | Параметр исходного C-объявления. |
| `inputs` | `crypto_argon2_inputs` | Параметр исходного C-объявления. |
| `extras` | `crypto_argon2_extras` | Параметр исходного C-объявления. |

```c
void crypto_argon2 ( uint8_t * hash , uint32_t hash_size , void * work_area , crypto_argon2_config config , crypto_argon2_inputs inputs , crypto_argon2_extras extras )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_argon2(hash := input_hash; hash_size := input_hash_size; work_area := input_work_area; config := input_config; inputs := input_inputs; extras := input_extras)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:181](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e60129d361b6c2e"></a>
## `crypto_blake2b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hash` | `uint8_t *` | Параметр исходного C-объявления. |
| `hash_size` | `size_t` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b(hash := input_hash; hash_size := input_hash_size; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:126](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2e3c77fe7175bf2"></a>
## `crypto_blake2b_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_blake2b_ctx *` | Параметр исходного C-объявления. |
| `hash` | `uint8_t *` | Параметр исходного C-объявления. |

```c
void crypto_blake2b_final ( crypto_blake2b_ctx * ctx , uint8_t * hash )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b_final(ctx := input_ctx; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:149](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de7d476f373255e6"></a>
## `crypto_blake2b_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_blake2b_ctx *` | Параметр исходного C-объявления. |
| `hash_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_blake2b_init ( crypto_blake2b_ctx * ctx , size_t hash_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b_init(ctx := input_ctx; hash_size := input_hash_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:144](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8951e2d212bfaa25"></a>
## `crypto_blake2b_keyed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hash` | `uint8_t *` | Параметр исходного C-объявления. |
| `hash_size` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const uint8_t *` | Параметр исходного C-объявления. |
| `key_size` | `size_t` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b_keyed(hash := input_hash; hash_size := input_hash_size; key := input_key; key_size := input_key_size; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e88c50881d8249e9"></a>
## `crypto_blake2b_keyed_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_blake2b_ctx *` | Параметр исходного C-объявления. |
| `hash_size` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const uint8_t *` | Параметр исходного C-объявления. |
| `key_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b_keyed_init(ctx := input_ctx; hash_size := input_hash_size; key := input_key; key_size := input_key_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:145](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e926c77875958ce"></a>
## `crypto_blake2b_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_blake2b_ctx *` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_blake2b_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:147](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de3740ee022f0358"></a>
## `crypto_chacha20_djb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cipher_text` | `uint8_t *` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const uint8_t *` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const uint8_t [ 32 ]` | Читаемый secret key 32-byte. |
| `nonce` | `const uint8_t [ 8 ]` | Читаемый 8-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

```c
uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )
```

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 8-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_chacha20_djb(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.c:220](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L220) · [monocypher.h:256](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256) · [monocypher.h:254](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L254) · [monocypher.h:256](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256)


<a id="method-capi_3ad2ad99796abd31"></a>
## `crypto_chacha20_h`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `uint8_t [ 32 ]` | Доступный для записи 32-байтовый адрес назначения. |
| `key` | `const uint8_t [ 32 ]` | Читаемый 32-байтовый ключ. |
| `in` | `const uint8_t [ 16 ]` | Читаемый входной byte 16, используемый в исходном состоянии ChaCha20. |

```c
void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )
```

HChaCha20 получает выходной byte 32 из байтового ключа 32 и входного byte 16. Реализация XChaCha20 использует его для получения подраздела перед вызовом ChaCha20.

**Результат:** Нет return value C; результат записывается в out.

Это специализированная конструкция, а не хеш общего назначения. См. [официальный раздел использования HChaCha20](https://monocypher.org/manual/chacha20), чтобы узнать об использовании по назначению.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_chacha20_h(out := input_out; key := input_key; in := input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.c:205](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L205) · [monocypher.h:250](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250) · [monocypher.h:250](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250)


<a id="method-capi_bfa8ba0694e99bdb"></a>
## `crypto_chacha20_ietf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cipher_text` | `uint8_t *` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const uint8_t *` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const uint8_t [ 32 ]` | Читаемый secret key 32-byte. |
| `nonce` | `const uint8_t [ 12 ]` | Читаемый 12-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint32_t` | Начальный index блока 64, представленный uint32_t. Убедитесь, что выбранный диапазон не переносится. |

```c
uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )
```

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 12-byte и счетчик блоков 32-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_chacha20_ietf(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.c:279](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L279) · [monocypher.h:262](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262) · [monocypher.h:262](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)


<a id="method-capi_013c815f79d9dcfb"></a>
## `crypto_chacha20_x`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cipher_text` | `uint8_t *` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const uint8_t *` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const uint8_t [ 32 ]` | Читаемый secret key 32-byte. |
| `nonce` | `const uint8_t [ 24 ]` | Читаемый 24-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

```c
uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )
```

XChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 24-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_chacha20_x(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.h:268](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268) · [monocypher.h:268](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)


<a id="method-capi_6149a30314b9161b"></a>
## `crypto_ed25519_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_ed25519_check(signature := input_signature; public_key := input_public_key; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:124](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b0dd7136ba9083e"></a>
## `crypto_ed25519_key_pair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `secret_key` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `seed` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_ed25519_key_pair(secret_key := input_secret_key; public_key := input_public_key; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:118](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a78da4aa22380e2d"></a>
## `crypto_ed25519_ph_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `message_hash` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_ed25519_ph_check(signature := input_signature; public_key := input_public_key; message_hash := input_message_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:132](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a587bd3d7d067776"></a>
## `crypto_ed25519_ph_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `secret_key` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `message_hash` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )
```

Варианты предварительного хеширования

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_ed25519_ph_sign(signature := input_signature; secret_key := input_secret_key; message_hash := input_message_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:128](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L128) · [monocypher-ed25519.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)


<a id="method-capi_01844052d53afd94"></a>
## `crypto_ed25519_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `secret_key` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_ed25519_sign(signature := input_signature; secret_key := input_secret_key; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:121](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2fea0e053aea5d6"></a>
## `crypto_eddsa_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_check(signature := input_signature; public_key := input_public_key; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:225](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dae24583143a317a"></a>
## `crypto_eddsa_check_equation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `h_ram` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_check_equation(signature := input_signature; public_key := input_public_key; h_ram := input_h_ram)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:240](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b14b575f514e503"></a>
## `crypto_eddsa_key_pair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `secret_key` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `public_key` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `seed` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_key_pair(secret_key := input_secret_key; public_key := input_public_key; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:219](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00f4586875e3d90b"></a>
## `crypto_eddsa_mul_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `a` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `b` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `c` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_mul_add(r := input_r; a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:235](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4be0922f97fad5d2"></a>
## `crypto_eddsa_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reduced` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `expanded` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_reduce(reduced := input_reduced; expanded := input_expanded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:234](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b08c4fc83c8e243d"></a>
## `crypto_eddsa_scalarbase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `point` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `scalar` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_scalarbase(point := input_point; scalar := input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:239](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b38ee4947a17e7c4"></a>
## `crypto_eddsa_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signature` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `secret_key` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_sign(signature := input_signature; secret_key := input_secret_key; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:222](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a96c4d4019746d8"></a>
## `crypto_eddsa_to_x25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x25519` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `eddsa` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )
```

Конвертация в X25519

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_to_x25519(x25519 := input_x25519; eddsa := input_eddsa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:229](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L229) · [monocypher.h:230](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)


<a id="method-capi_afb124e58d90502c"></a>
## `crypto_eddsa_trim_scalar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `in` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )
```

Строительные блоки EdDSA

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_eddsa_trim_scalar(out := input_out; in := input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:232](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L232) · [monocypher.h:233](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)


<a id="method-capi_cce8dc061933a130"></a>
## `crypto_elligator_key_pair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hidden` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `secret_key` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `seed` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )
```

Простое в использовании создание key pair

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_elligator_key_pair(hidden := input_hidden; secret_key := input_secret_key; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:313](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L313) · [monocypher.h:314](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)


<a id="method-capi_df3d146475a350d5"></a>
## `crypto_elligator_map`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `curve` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `hidden` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_elligator_map(curve := input_curve; hidden := input_hidden)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:309](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96bd24b8a048b54f"></a>
## `crypto_elligator_rev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hidden` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `curve` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `tweak` | `uint8_t` | Параметр исходного C-объявления. |

```c
int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_elligator_rev(hidden := input_hidden; curve := input_curve; tweak := input_tweak)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:310](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e42d998e7a39d1a6"></a>
## `crypto_poly1305`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mac` | `uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )
```

Поли 1305 ---------

Это *одноразовый* аутентификатор.
Раскрытие Mac открывает ключ.
См. crypto_lock() о том, как правильно его использовать.

Прямой интерфейс

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_poly1305(mac := input_mac; message := input_message; message_size := input_message_size; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)


<a id="method-capi_3d051ae3f26dc6ff"></a>
## `crypto_poly1305_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_poly1305_ctx *` | Параметр исходного C-объявления. |
| `mac` | `uint8_t [ 16 ]` | Параметр исходного C-объявления. |

```c
void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_poly1305_final(ctx := input_ctx; mac := input_mac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b62de33bdd3f09f5"></a>
## `crypto_poly1305_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_poly1305_ctx *` | Параметр исходного C-объявления. |
| `key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_poly1305_init(ctx := input_ctx; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d5b01688ef6eb2c"></a>
## `crypto_poly1305_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_poly1305_ctx *` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_poly1305_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e861f9254ba496e9"></a>
## `crypto_sha512`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hash` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512(hash := input_hash; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:90](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a027cc20a641bf6a"></a>
## `crypto_sha512_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_ctx *` | Параметр исходного C-объявления. |
| `hash` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_final(ctx := input_ctx; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:89](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_878bb623edff5862"></a>
## `crypto_sha512_hkdf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `okm` | `uint8_t *` | Параметр исходного C-объявления. |
| `okm_size` | `size_t` | Параметр исходного C-объявления. |
| `ikm` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ikm_size` | `size_t` | Параметр исходного C-объявления. |
| `salt` | `const uint8_t *` | Параметр исходного C-объявления. |
| `salt_size` | `size_t` | Параметр исходного C-объявления. |
| `info` | `const uint8_t *` | Параметр исходного C-объявления. |
| `info_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hkdf(okm := input_okm; okm_size := input_okm_size; ikm := input_ikm; ikm_size := input_ikm_size; salt := input_salt; salt_size := input_salt_size; info := input_info; info_size := input_info_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:109](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69de428f899daf0e"></a>
## `crypto_sha512_hkdf_expand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `okm` | `uint8_t *` | Параметр исходного C-объявления. |
| `okm_size` | `size_t` | Параметр исходного C-объявления. |
| `prk` | `const uint8_t *` | Параметр исходного C-объявления. |
| `prk_size` | `size_t` | Параметр исходного C-объявления. |
| `info` | `const uint8_t *` | Параметр исходного C-объявления. |
| `info_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hkdf_expand(okm := input_okm; okm_size := input_okm_size; prk := input_prk; prk_size := input_prk_size; info := input_info; info_size := input_info_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:106](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf86fd4fb260b8f1"></a>
## `crypto_sha512_hmac`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hmac` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `key` | `const uint8_t *` | Параметр исходного C-объявления. |
| `key_size` | `size_t` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hmac(hmac := input_hmac; key := input_key; key_size := input_key_size; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:100](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05e5221c2744eeae"></a>
## `crypto_sha512_hmac_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_hmac_ctx *` | Параметр исходного C-объявления. |
| `hmac` | `uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hmac_final(ctx := input_ctx; hmac := input_hmac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:99](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0feee801d7e96315"></a>
## `crypto_sha512_hmac_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_hmac_ctx *` | Параметр исходного C-объявления. |
| `key` | `const uint8_t *` | Параметр исходного C-объявления. |
| `key_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hmac_init(ctx := input_ctx; key := input_key; key_size := input_key_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:95](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d7fec1b59857b41"></a>
## `crypto_sha512_hmac_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_hmac_ctx *` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_hmac_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:97](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_485f062d722ec821"></a>
## `crypto_sha512_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_ctx *` | Параметр исходного C-объявления. |

```c
void crypto_sha512_init ( crypto_sha512_ctx * ctx )
```

SHA 512 -------

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_init(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:84](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L84) · [monocypher-ed25519.h:86](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)


<a id="method-capi_6533ea3b35cd76ef"></a>
## `crypto_sha512_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `crypto_sha512_ctx *` | Параметр исходного C-объявления. |
| `message` | `const uint8_t *` | Параметр исходного C-объявления. |
| `message_size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_sha512_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher-ed25519.h:87](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4413cc7f1b85b981"></a>
## `crypto_verify16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const uint8_t [ 16 ]` | Параметр исходного C-объявления. |
| `b` | `const uint8_t [ 16 ]` | Параметр исходного C-объявления. |

```c
int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_verify16(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:70](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5bd910ce5815e10"></a>
## `crypto_verify32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `b` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_verify32(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:71](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef1a6a609a38235d"></a>
## `crypto_verify64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |
| `b` | `const uint8_t [ 64 ]` | Параметр исходного C-объявления. |

```c
int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_verify64(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:72](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77bf5443b313f4b8"></a>
## `crypto_wipe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `secret` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void crypto_wipe ( void * secret , size_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_wipe(secret := input_secret; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:77](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcbcd438516c5b1d"></a>
## `crypto_x25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `raw_shared_secret` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `your_secret_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `their_public_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519(raw_shared_secret := input_raw_shared_secret; your_secret_key := input_your_secret_key; their_public_key := input_their_public_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:194](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1016e58fc612ff24"></a>
## `crypto_x25519_dirty_fast`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `sk` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519_dirty_fast(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:212](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bff702dac6edc445"></a>
## `crypto_x25519_dirty_small`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `sk` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

"Dirty" версии x25519_public_key(). Используйте с crypto_elligator_rev(). Утечка bit 3 private key.

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519_dirty_small(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:208](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L208) · [monocypher.h:211](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L211)


<a id="method-capi_9b94762901977381"></a>
## `crypto_x25519_inverse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blind_salt` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `private_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `curve_point` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )
```

скаляр "division" Используется для OPRF. Имейте в виду, что экспоненциальное ослепление менее безопасно, чем key exchange Диффи-Хеллмана.

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519_inverse(blind_salt := input_blind_salt; private_key := input_private_key; curve_point := input_curve_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:201](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L201) · [monocypher.h:204](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L204)


<a id="method-capi_ed05323c05397ef7"></a>
## `crypto_x25519_public_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `public_key` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `secret_key` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )
```

key exchange (X-25519) ----------------------

Общие секреты не совсем случайны.
Хэшируйте их, чтобы получить фактический общий ключ.

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519_public_key(public_key := input_public_key; secret_key := input_secret_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:187](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L187) · [monocypher.h:192](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L192)


<a id="method-capi_5ded4ce4c812af2e"></a>
## `crypto_x25519_to_eddsa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `eddsa` | `uint8_t [ 32 ]` | Параметр исходного C-объявления. |
| `x25519` | `const uint8_t [ 32 ]` | Параметр исходного C-объявления. |

```c
void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )
```

Преобразование в EdDSA

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\monocypher\crypto_x25519_to_eddsa(eddsa := input_eddsa; x25519 := input_x25519)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [monocypher.h:198](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L198) · [monocypher.h:199](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)
