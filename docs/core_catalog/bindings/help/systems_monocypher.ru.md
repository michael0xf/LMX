# systems:monocypher — справка по методам

Закреплённая версия исходников: `4.0.3`. Лицензия: BSD-2-Clause OR CC0-1.0.

<a id="example"></a>
## Пример на LMX · `crypto_verify16`

Сравним два блока по 16 байтов. Первый заполнен нулями, во втором первый байт равен 1, а остальные нулевые.

```lm2
SameBlock:
    const: @[]uint8_t: first
    const: @[]uint8_t: second
    return: int
    run:
        int: status := crypto\monocypher\crypto_verify16(first second)
        return: status = 0
```

Библиотека возвращает −1 при различии. Метод проверяет равенство кода нулю и здесь даёт ложь.

[`crypto_verify16`](#method-capi_4413cc7f1b85b981)

## Практические примеры

- [Проверить шифртекст и открытый заголовок сообщения](#scenario-monocypher-authenticated-message)
- [Сверить BLAKE2b по известному вектору и по частям](#scenario-monocypher-blake2b-stream)
- [Получить общий секрет у двух участников](#scenario-monocypher-shared-secret)
- [Проверить подпись и обнаружить подмену сообщения](#scenario-monocypher-signed-message)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_65d0083669bd7a23"></a>
## `crypto_aead_init_djb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const: @[]uint8_t` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const: @[]uint8_t` | 8-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе. † |

```c
void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_djb`](../crypto.lm2#L25979):**

```lm2
crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
```

**Реализация C:** [monocypher.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2915)

Источник: [monocypher.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-105) · [Адаптер LMX: crypto.lm2:25971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25971)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:105 (monocypher: crypto_aead_init_djb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-105) · [Адаптер LMX: crypto.lm2:25971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25971)


<a id="method-capi_9d25129663d315e5"></a>
## `crypto_aead_init_ietf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const: @[]uint8_t` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const: @[]uint8_t` | 12-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе. † |

```c
void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_ietf`](../crypto.lm2#L25992):**

```lm2
crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
```

**Реализация C:** [monocypher.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2923)

Источник: [monocypher.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-107) · [Адаптер LMX: crypto.lm2:25984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25984)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:107 (monocypher: crypto_aead_init_ietf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-107) · [Адаптер LMX: crypto.lm2:25984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25984)


<a id="method-capi_9651e5e3be7c7a79"></a>
## `crypto_aead_init_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `key` | `const: @[]uint8_t` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const: @[]uint8_t` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |

```c
void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_init_x`](../crypto.lm2#L25966):**

```lm2
crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
```

**Реализация C:** [monocypher.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2907)

Источник: [monocypher.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:25958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25958)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:103 (monocypher: crypto_aead_init_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:25958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25958)


<a id="method-capi_227491c20a823ef3"></a>
## `crypto_aead_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Буфер для записи байтов зашифрованного сообщения. † |
| `mac` | `@[]uint8_t` | Буфер для записи 16-байтного кода аутентификации сообщения. † |
| `key` | `const: @[]uint8_t` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const: @[]uint8_t` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |
| `ad` | `const: @uint8_t` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `plain_text` | `const: @uint8_t` | Исходные байты сообщения для шифрования и аутентификации. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

```c
void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_lock`](../crypto.lm2#L26421):**

```lm2
crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
```

**Реализация C:** [monocypher.c:2963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2963)

Источник: [monocypher.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:26402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26402)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:82 (monocypher: crypto_aead_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:26402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26402)


<a id="method-capi_0316a740b1025af2"></a>
## `crypto_aead_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `plain_text` | `@uint8_t` | Буфер для записи расшифрованных байтов сообщения при успешной проверке подлинности. † |
| `mac` | `const: @[]uint8_t` | Переданный 16-байтный код аутентификации, сверяемый с сообщением. † |
| `ad` | `const: @uint8_t` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `cipher_text` | `const: @uint8_t` | Байты зашифрованного сообщения для проверки подлинности и расшифрования. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

**Тип результата LMX:** `int`.

```c
int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_aead_read`](../crypto.lm2#L26015):**

```lm2
crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
```

**Реализация C:** [monocypher.c:2944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2944)

Источник: [monocypher.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:25997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25997)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:115 (monocypher: crypto_aead_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:25997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25997)


<a id="method-capi_7adfb907ea5532f1"></a>
## `crypto_aead_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_text` | `@uint8_t` | Буфер для записи расшифрованных байтов сообщения при успешной проверке подлинности. † |
| `mac` | `const: @[]uint8_t` | Переданный 16-байтный код аутентификации, сверяемый с сообщением. † |
| `key` | `const: @[]uint8_t` | 32-байтный секретный ключ для шифрования и аутентификации сообщения. † |
| `nonce` | `const: @[]uint8_t` | 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе. † |
| `ad` | `const: @uint8_t` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `cipher_text` | `const: @uint8_t` | Байты зашифрованного сообщения для проверки подлинности и расшифрования. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

**Тип результата LMX:** `int`.

```c
int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_aead_unlock`](../crypto.lm2#L26220):**

```lm2
crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
```

**Реализация C:** [monocypher.c:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2974)

Источник: [monocypher.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:26200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26200)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:88 (monocypher: crypto_aead_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:26200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26200)

<a id="scenario-monocypher-authenticated-message"></a>
**Проверить шифртекст и открытый заголовок сообщения**

Зашифруем сообщение «launch at dawn», связав его с четырьмя открытыми байтами заголовка. Ключ и nonce заданы явно для воспроизводимости этого примера.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherAuthenticatedMessage:
    return: int
    run:
        [32]uint8_t: key
        [24]uint8_t: nonce
        []uint8_t: header := [1 0 2 0]
        []uint8_t: message := [108 97 117 110 99 104 32 97 116 32 100 97 119 110]
        [14]uint8_t: ciphertext
        [14]uint8_t: restored
        [16]uint8_t: tag
        size_t: i := 0
        while: i < 32
            key[i] := i
            i += 1
        i := 0
        while: i < 24
            nonce[i] := 80 + i
            i += 1
        crypto\crypto_aead_lock(@ciphertext[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @message[0] 14)
        int: ok := crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
        if: ok != 0
            ok := Standard\memcmp(@restored[0] @message[0] 14) = 0
        ciphertext[0] ^= 1
        if: crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
            ok := 0
        ciphertext[0] ^= 1
        header[0] ^= 1
        if: crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
            ok := 0
        crypto\crypto_wipe(@key[0] 32)
        crypto\crypto_wipe(@restored[0] 14)
        if: ok = 0
            return: 1
        Standard\puts("monocypher-authenticated-message: ok")
        return: 0
```

Исходное сообщение проходит проверку и восстанавливается. Изменение одного байта шифртекста или заголовка вызывает отказ проверки подлинности.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_8a83be9eb1a02676"></a>
## `crypto_aead_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков. † |
| `cipher_text` | `@uint8_t` | Буфер для записи байтов зашифрованного сообщения. † |
| `mac` | `@[]uint8_t` | Буфер для записи 16-байтного кода аутентификации сообщения. † |
| `ad` | `const: @uint8_t` | Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными. † |
| `ad_size` | `size_t` | Длина или размер данных, на которые ссылается `ad`. † |
| `plain_text` | `const: @uint8_t` | Исходные байты сообщения для шифрования и аутентификации. † |
| `text_size` | `size_t` | Длина открытого текста и шифротекста в байтах. † |

```c
void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_aead_write`](../crypto.lm2#L26037):**

```lm2
crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
```

**Реализация C:** [monocypher.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2931)

Источник: [monocypher.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-110) · [Адаптер LMX: crypto.lm2:26020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26020)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:110 (monocypher: crypto_aead_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-110) · [Адаптер LMX: crypto.lm2:26020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26020)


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

**Форма вызова [`crypto_argon2`](../crypto.lm2#L26397):**

```lm2
crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
```

**Реализация C:** [monocypher.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-749)

Источник: [monocypher.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-181) · [Адаптер LMX: crypto.lm2:26383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:181 (monocypher: crypto_argon2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-181) · [Адаптер LMX: crypto.lm2:26383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26383)


<a id="method-capi_5e60129d361b6c2e"></a>
## `crypto_blake2b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@uint8_t` | Буфер для записи хеша BLAKE2b выбранной длины. † |
| `hash_size` | `size_t` | Длина или размер данных, на которые ссылается `hash`. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b`](../crypto.lm2#L26317):**

```lm2
crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
```

**Реализация C:** [monocypher.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-650)

Источник: [monocypher.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:26306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26306)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:126 (monocypher: crypto_blake2b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:26306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26306)

<a id="scenario-monocypher-blake2b-stream"></a>
**Сверить BLAKE2b по известному вектору и по частям**

Вычислим 32-байтный BLAKE2b сообщения «abc» одним вызовом и двумя обновлениями: сначала «a», затем «bc».

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherBlake2bStream:
    return: int
    run:
        []uint8_t: message := [97 98 99]
        []uint8_t: expected := [0xbd 0xdd 0x81 0x3c 0x63 0x42 0x39 0x72 0x31 0x71 0xef 0x3f 0xee 0x98 0x57 0x9b 0x94 0x96 0x4e 0x3b 0xb1 0xcb 0x3e 0x42 0x72 0x62 0xc8 0xc0 0x68 0xd5 0x23 0x19]
        [32]uint8_t: direct
        [32]uint8_t: streamed
        crypto\monocypher\crypto_blake2b_ctx: state
        crypto\crypto_blake2b(@direct[0] 32 @message[0] 3)
        crypto\crypto_blake2b_init(@state 32)
        crypto\crypto_blake2b_update(@state @message[0] 1)
        crypto\crypto_blake2b_update(@state @message[1] 2)
        crypto\crypto_blake2b_final(@state @streamed[0])
        if: crypto\crypto_verify32(@direct[0] @expected[0]) != 0
            return: 1
        if: crypto\crypto_verify32(@streamed[0] @expected[0]) != 0
            return: 1
        Standard\puts("monocypher-blake2b-stream: ok")
        return: 0
```

Оба способа дают один известный хеш, начинающийся с BDDD813C. Размер результата задаётся при инициализации, а final завершает состояние потока.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`crypto_blake2b_final`](../crypto.lm2#L26064):**

```lm2
crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
```

**Реализация C:** [monocypher.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-628)

Источник: [monocypher.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:26057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26057)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:149 (monocypher: crypto_blake2b_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:26057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26057)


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

**Форма вызова [`crypto_blake2b_init`](../crypto.lm2#L26076):**

```lm2
crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
```

**Реализация C:** [monocypher.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-555)

Источник: [monocypher.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:26069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:144 (monocypher: crypto_blake2b_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:26069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26069)


<a id="method-capi_8951e2d212bfaa25"></a>
## `crypto_blake2b_keyed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@uint8_t` | Буфер для записи хеша BLAKE2b выбранной длины. † |
| `hash_size` | `size_t` | Длина или размер данных, на которые ссылается `hash`. † |
| `key` | `const: @uint8_t` | Байты секретного ключа для вычисления BLAKE2b с ключом. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_keyed`](../crypto.lm2#L26360):**

```lm2
crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
```

**Реализация C:** [monocypher.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-640)

Источник: [monocypher.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26345)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:129 (monocypher: crypto_blake2b_keyed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26345)


<a id="method-capi_e88c50881d8249e9"></a>
## `crypto_blake2b_keyed_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `hash_size` | `size_t` | Требуемая длина хеша BLAKE2b в байтах. † |
| `key` | `const: @uint8_t` | Байты секретного ключа для вычисления BLAKE2b с ключом. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

```c
void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_keyed_init`](../crypto.lm2#L26092):**

```lm2
crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
```

**Реализация C:** [monocypher.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-531)

Источник: [monocypher.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-145) · [Адаптер LMX: crypto.lm2:26081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26081)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:145 (monocypher: crypto_blake2b_keyed_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-145) · [Адаптер LMX: crypto.lm2:26081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26081)


<a id="method-capi_4e926c77875958ce"></a>
## `crypto_blake2b_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_blake2b_update`](../crypto.lm2#L26052):**

```lm2
crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
```

**Реализация C:** [monocypher.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-560)

Источник: [monocypher.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-147) · [Адаптер LMX: crypto.lm2:26042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:147 (monocypher: crypto_blake2b_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-147) · [Адаптер LMX: crypto.lm2:26042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26042)


<a id="method-capi_de3740ee022f0358"></a>
## `crypto_chacha20_djb`

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 8-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const: @uint8_t` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const: @[]uint8_t` | Читаемый secret key 32-byte. |
| `nonce` | `const: @[]uint8_t` | Читаемый 8-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )
```

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

**Форма вызова [`crypto_chacha20_djb`](../crypto.lm2#L26274):**

```lm2
crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

</details>

**Реализация C:** [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220)

Источник: [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220) · [monocypher.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-256) · [Адаптер LMX: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26252) · [monocypher.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-254) · [Адаптер LMX: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:256 (monocypher: crypto_chacha20_djb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-256) · [Адаптер LMX: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26252)


<a id="method-capi_3ad2ad99796abd31"></a>
## `crypto_chacha20_h`

HChaCha20 получает выходной byte 32 из байтового ключа 32 и входного byte 16. Реализация XChaCha20 использует его для получения подраздела перед вызовом ChaCha20.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@[]uint8_t` | Доступный для записи 32-байтовый адрес назначения. |
| `key` | `const: @[]uint8_t` | Читаемый 32-байтовый ключ. |
| `in` | `const: @[]uint8_t` | Читаемый входной byte 16, используемый в исходном состоянии ChaCha20. |

```c
void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )
```

**Результат:** Нет return value C; результат записывается в out.

**Форма вызова [`crypto_chacha20_h`](../crypto.lm2#L26579):**

```lm2
crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это специализированная конструкция, а не хеш общего назначения. См. [официальный раздел использования HChaCha20](https://monocypher.org/manual/chacha20), чтобы узнать об использовании по назначению.

</details>

**Реализация C:** [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

Источник: [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205) · [monocypher.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-250) · [Адаптер LMX: crypto.lm2:26568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26568)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:250 (monocypher: crypto_chacha20_h)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-250) · [Адаптер LMX: crypto.lm2:26568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26568)


<a id="method-capi_bfa8ba0694e99bdb"></a>
## `crypto_chacha20_ietf`

ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 12-byte и счетчик блоков 32-bit. Нулевой plain_text запрашивает необработанный stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const: @uint8_t` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const: @[]uint8_t` | Читаемый secret key 32-byte. |
| `nonce` | `const: @[]uint8_t` | Читаемый 12-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint32_t` | Начальный index блока 64, представленный uint32_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )
```

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

**Форма вызова [`crypto_chacha20_ietf`](../crypto.lm2#L26247):**

```lm2
crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

</details>

**Реализация C:** [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279)

Источник: [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279) · [monocypher.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:26225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26225)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:262 (monocypher: crypto_chacha20_ietf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:26225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26225)


<a id="method-capi_013c815f79d9dcfb"></a>
## `crypto_chacha20_x`

XChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 24-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cipher_text` | `@uint8_t` | Доступное для записи место назначения для text_size byte. Это может быть plain_text; в противном случае их регионы не должны пересекаться. |
| `plain_text` | `const: @uint8_t` | Читаемый ввод byte text_size или собственный нуль для нулевого ввода. |
| `text_size` | `size_t` | Количество byte read-write. Последний частичный блок byte 64 занимает целое значение счетчика. |
| `key` | `const: @[]uint8_t` | Читаемый secret key 32-byte. |
| `nonce` | `const: @[]uint8_t` | Читаемый 24-byte nonce; сохраняйте уникальность позиции stream ключей/нонсов для разных сообщений. |
| `ctr` | `uint64_t` | Начальный index блока 64, представленный uint64_t. Убедитесь, что выбранный диапазон не переносится. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )
```

**Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

**Форма вызова [`crypto_chacha20_x`](../crypto.lm2#L26301):**

```lm2
crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

</details>

**Реализация C:** [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288)

Источник: [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:26279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:268 (monocypher: crypto_chacha20_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:26279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26279)


<a id="method-capi_6149a30314b9161b"></a>
## `crypto_ed25519_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const: @[]uint8_t` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message` | `const: @uint8_t` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `int`.

```c
int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_ed25519_check`](../crypto.lm2#L25934):**

```lm2
crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-475)

Источник: [monocypher-ed25519.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:124 (monocypher: crypto_ed25519_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)


<a id="method-capi_4b0dd7136ba9083e"></a>
## `crypto_ed25519_key_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secret_key` | `@[]uint8_t` | Буфер для записи созданного 64-байтного представления секретного ключа подписи. † |
| `public_key` | `@[]uint8_t` | Буфер для записи созданного 32-байтного открытого ключа подписи. † |
| `seed` | `@[]uint8_t` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_key_pair`](../crypto.lm2#L26687):**

```lm2
crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
```

**Реализация C:** [monocypher-ed25519.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-417)

Источник: [monocypher-ed25519.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-118) · [Адаптер LMX: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:118 (monocypher: crypto_ed25519_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-118) · [Адаптер LMX: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)


<a id="method-capi_a78da4aa22380e2d"></a>
## `crypto_ed25519_ph_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const: @[]uint8_t` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message_hash` | `const: @[]uint8_t` | Заранее вычисленный 64-байтный хеш SHA-512 сообщения для варианта подписи с предварительным хешированием. † |

**Тип результата LMX:** `int`.

```c
int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_ed25519_ph_check`](../crypto.lm2#L25903):**

```lm2
crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
```

**Реализация C:** [monocypher-ed25519.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-492)

Источник: [monocypher-ed25519.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-132) · [Адаптер LMX: crypto.lm2:25893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25893)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:132 (monocypher: crypto_ed25519_ph_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-132) · [Адаптер LMX: crypto.lm2:25893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25893)


<a id="method-capi_a587bd3d7d067776"></a>
## `crypto_ed25519_ph_sign`

Варианты предварительного хеширования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `@[]uint8_t` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const: @[]uint8_t` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message_hash` | `const: @[]uint8_t` | Заранее вычисленный 64-байтный хеш SHA-512 сообщения для варианта подписи с предварительным хешированием. † |

```c
void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_ph_sign`](../crypto.lm2#L26642):**

```lm2
crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
```

**Реализация C:** [monocypher-ed25519.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-485)

Источник: [monocypher-ed25519.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-128) · [Адаптер LMX: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632) · [monocypher-ed25519.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:129 (monocypher: crypto_ed25519_ph_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632)


<a id="method-capi_01844052d53afd94"></a>
## `crypto_ed25519_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `@[]uint8_t` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const: @[]uint8_t` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message` | `const: @uint8_t` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_ed25519_sign`](../crypto.lm2#L26619):**

```lm2
crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-469)

Источник: [monocypher-ed25519.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:121 (monocypher: crypto_ed25519_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)


<a id="method-capi_b2fea0e053aea5d6"></a>
## `crypto_eddsa_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const: @[]uint8_t` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `message` | `const: @uint8_t` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `int`.

```c
int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_eddsa_check`](../crypto.lm2#L25942):**

```lm2
crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
```

**Реализация C:** [monocypher.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2363)

Источник: [monocypher.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-225) · [Адаптер LMX: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:225 (monocypher: crypto_eddsa_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-225) · [Адаптер LMX: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

<a id="scenario-monocypher-signed-message"></a>
**Проверить подпись и обнаружить подмену сообщения**

Из заданного seed получим пару ключей Monocypher EdDSA и подпишем четыре байта «pay:». Проверка использует только открытый ключ.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherSignedMessage:
    return: int
    run:
        [32]uint8_t: seed
        [64]uint8_t: secret
        [32]uint8_t: publicKey
        [64]uint8_t: signature
        []uint8_t: message := [112 97 121 58]
        size_t: i := 0
        while: i < 32
            seed[i] := i + 7
            i += 1
        crypto\crypto_eddsa_key_pair(@secret[0] @publicKey[0] @seed[0])
        crypto\crypto_eddsa_sign(@signature[0] @secret[0] @message[0] 4)
        int: ok := crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
        message[0] ^= 1
        if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
            ok := 0
        message[0] ^= 1
        signature[12] ^= 1
        if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
            ok := 0
        crypto\crypto_wipe(@secret[0] 64)
        crypto\crypto_wipe(@seed[0] 32)
        if: ok = 0
            return: 1
        Standard\puts("monocypher-signed-message: ok")
        return: 0
```

Исходное сообщение принимается, а изменение сообщения или подписи отвергается. Секретный ключ удаляется из временного буфера после работы.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_dae24583143a317a"></a>
## `crypto_eddsa_check_equation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-байтная цифровая подпись, подлинность которой проверяется. † |
| `public_key` | `const: @[]uint8_t` | 32-байтный открытый ключ подписавшего, используемый для проверки подписи. † |
| `h_ram` | `const: @[]uint8_t` | Приведённый 32-байтный скаляр проверки, полученный из компоненты подписи, открытого ключа и сообщения. † |

**Тип результата LMX:** `int`.

```c
int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_eddsa_check_equation`](../crypto.lm2#L25918):**

```lm2
crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
```

**Реализация C:** [monocypher.c:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2000)

Источник: [monocypher.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:25908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25908)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:240 (monocypher: crypto_eddsa_check_equation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:25908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25908)


<a id="method-capi_8b14b575f514e503"></a>
## `crypto_eddsa_key_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secret_key` | `@[]uint8_t` | Буфер для записи созданного 64-байтного представления секретного ключа подписи. † |
| `public_key` | `@[]uint8_t` | Буфер для записи созданного 32-байтного открытого ключа подписи. † |
| `seed` | `@[]uint8_t` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_key_pair`](../crypto.lm2#L26694):**

```lm2
crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
```

**Реализация C:** [monocypher.c:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2248)

Источник: [monocypher.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-219) · [Адаптер LMX: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:219 (monocypher: crypto_eddsa_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-219) · [Адаптер LMX: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)


<a id="method-capi_00f4586875e3d90b"></a>
## `crypto_eddsa_mul_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[]uint8_t` | Буфер для скаляра (a × b + c), приведённого по модулю порядка группы. † |
| `a` | `const: @[]uint8_t` | Один из двух входных скалярных множителей в выражении (a × b + c). † |
| `b` | `const: @[]uint8_t` | Один из двух входных скалярных множителей в выражении (a × b + c). † |
| `c` | `const: @[]uint8_t` | Входной скаляр, добавляемый к произведению a × b перед приведением. † |

```c
void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_mul_add`](../crypto.lm2#L26563):**

```lm2
crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
```

**Реализация C:** [monocypher.c:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1699)

Источник: [monocypher.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:26553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26553)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:235 (monocypher: crypto_eddsa_mul_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:26553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26553)


<a id="method-capi_4be0922f97fad5d2"></a>
## `crypto_eddsa_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reduced` | `@[]uint8_t` | Буфер для 32-байтного скаляра с младшими байтами вперёд, приведённого по модулю порядка группы. † |
| `expanded` | `const: @[]uint8_t` | Входное 64-байтное целое с младшими байтами вперёд для приведения по модулю порядка группы. † |

```c
void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_reduce`](../crypto.lm2#L26604):**

```lm2
crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
```

**Реализация C:** [monocypher.c:1690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1690)

Источник: [monocypher.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:26598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26598)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:234 (monocypher: crypto_eddsa_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:26598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26598)


<a id="method-capi_b08c4fc83c8e243d"></a>
## `crypto_eddsa_scalarbase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `point` | `@[]uint8_t` | Буфер для закодированной точки кривой, полученной умножением базовой точки на scalar. † |
| `scalar` | `const: @[]uint8_t` | 32-байтный скалярный множитель базовой точки кривой. † |

```c
void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_scalarbase`](../crypto.lm2#L26499):**

```lm2
crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
```

**Реализация C:** [monocypher.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2240)

Источник: [monocypher.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:26492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:239 (monocypher: crypto_eddsa_scalarbase)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:26492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26492)


<a id="method-capi_b38ee4947a17e7c4"></a>
## `crypto_eddsa_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signature` | `@[]uint8_t` | Буфер для записи 64-байтной цифровой подписи. † |
| `secret_key` | `const: @[]uint8_t` | 64-байтное представление секретного ключа подписывающего для создания подписи. † |
| `message` | `const: @uint8_t` | Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_sign`](../crypto.lm2#L26627):**

```lm2
crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
```

**Реализация C:** [monocypher.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2335)

Источник: [monocypher.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-222) · [Адаптер LMX: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:222 (monocypher: crypto_eddsa_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-222) · [Адаптер LMX: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)


<a id="method-capi_1a96c4d4019746d8"></a>
## `crypto_eddsa_to_x25519`

Конвертация в X25519

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x25519` | `@[]uint8_t` | Буфер для открытого ключа, преобразованного в представление кривой X25519. † |
| `eddsa` | `const: @[]uint8_t` | Закодированный открытый ключ EdDSA для преобразования в X25519. † |

```c
void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_to_x25519`](../crypto.lm2#L26521):**

```lm2
crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
```

**Реализация C:** [monocypher.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2374)

Источник: [monocypher.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-229) · [Адаптер LMX: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514) · [monocypher.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-230) · [Адаптер LMX: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:230 (monocypher: crypto_eddsa_to_x25519)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-230) · [Адаптер LMX: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514)


<a id="method-capi_afb124e58d90502c"></a>
## `crypto_eddsa_trim_scalar`

Строительные блоки EdDSA

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@[]uint8_t` | Буфер для скаляра после установки и очистки битов по правилам EdDSA. † |
| `in` | `const: @[]uint8_t` | Входные байты скаляра, к которым применяются правила установки и очистки битов EdDSA. † |

```c
void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_eddsa_trim_scalar`](../crypto.lm2#L26471):**

```lm2
crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
```

**Реализация C:** [monocypher.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1501)

Источник: [monocypher.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-232) · [Адаптер LMX: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464) · [monocypher.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-233) · [Адаптер LMX: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:233 (monocypher: crypto_eddsa_trim_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-233) · [Адаптер LMX: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464)


<a id="method-capi_cce8dc061933a130"></a>
## `crypto_elligator_key_pair`

Простое в использовании создание key pair

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hidden` | `@[]uint8_t` | Буфер для 32-байтного представителя Elligator открытой точки кривой. † |
| `secret_key` | `@[]uint8_t` | Буфер для 32-байтного секретного скаляра, соответствующего скрытому представлению открытого ключа. † |
| `seed` | `@[]uint8_t` | Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей. † |

```c
void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_elligator_key_pair`](../crypto.lm2#L26720):**

```lm2
crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
```

**Реализация C:** [monocypher.c:2746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2746)

Источник: [monocypher.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-313) · [Адаптер LMX: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26710) · [monocypher.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-314) · [Адаптер LMX: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26710)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:314 (monocypher: crypto_elligator_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-314) · [Адаптер LMX: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26710)


<a id="method-capi_df3d146475a350d5"></a>
## `crypto_elligator_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curve` | `@[]uint8_t` | Буфер для закодированной точки кривой, полученной из скрытого представителя. † |
| `hidden` | `const: @[]uint8_t` | 32-байтный представитель Elligator для отображения в точку кривой. † |

```c
void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_elligator_map`](../crypto.lm2#L26449):**

```lm2
crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
```

**Реализация C:** [monocypher.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2655)

Источник: [monocypher.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-309) · [Адаптер LMX: crypto.lm2:26443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:309 (monocypher: crypto_elligator_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-309) · [Адаптер LMX: crypto.lm2:26443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26443)


<a id="method-capi_96bd24b8a048b54f"></a>
## `crypto_elligator_rev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hidden` | `@[]uint8_t` | Буфер для 32-байтного представителя Elligator открытой точки кривой. † |
| `curve` | `const: @[]uint8_t` | Закодированная точка кривой, для которой ищется представитель Elligator. † |
| `tweak` | `uint8_t` | Биты выбора обратного представителя и двух дополнительных битов его кодирования. † |

**Тип результата LMX:** `int`.

```c
int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_elligator_rev`](../crypto.lm2#L26593):**

```lm2
crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
```

**Реализация C:** [monocypher.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2715)

Источник: [monocypher.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-310) · [Адаптер LMX: crypto.lm2:26584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26584)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:310 (monocypher: crypto_elligator_rev)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-310) · [Адаптер LMX: crypto.lm2:26584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26584)


<a id="method-capi_e42d998e7a39d1a6"></a>
## `crypto_poly1305`

Поли 1305 ---------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mac` | `@[]uint8_t` | Буфер для записи 16-байтного кода аутентификации сообщения Poly1305. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |
| `key` | `const: @[]uint8_t` | 32-байтный одноразовый ключ аутентификации Poly1305. † |

```c
void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305`](../crypto.lm2#L26438):**

```lm2
crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это *одноразовый* аутентификатор.
Раскрытие Mac открывает ключ.
См. crypto_lock() о том, как правильно его использовать.

Прямой интерфейс

</details>

**Реализация C:** [monocypher.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-443)

Источник: [monocypher.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-276) · [Адаптер LMX: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26426) · [monocypher.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:284 (monocypher: crypto_poly1305)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26426)


<a id="method-capi_3d051ae3f26dc6ff"></a>
## `crypto_poly1305_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `mac` | `@[]uint8_t` | Буфер для записи 16-байтного кода аутентификации сообщения Poly1305. † |

```c
void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_final`](../crypto.lm2#L26131):**

```lm2
crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
```

**Реализация C:** [monocypher.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-414)

Источник: [monocypher.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:26124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26124)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:302 (monocypher: crypto_poly1305_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:26124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26124)


<a id="method-capi_b62de33bdd3f09f5"></a>
## `crypto_poly1305_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `key` | `const: @[]uint8_t` | 32-байтный одноразовый ключ аутентификации Poly1305. † |

```c
void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_init`](../crypto.lm2#L26104):**

```lm2
crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
```

**Реализация C:** [monocypher.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-367)

Источник: [monocypher.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-299) · [Адаптер LMX: crypto.lm2:26097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26097)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:299 (monocypher: crypto_poly1305_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-299) · [Адаптер LMX: crypto.lm2:26097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26097)


<a id="method-capi_1d5b01688ef6eb2c"></a>
## `crypto_poly1305_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_poly1305_update`](../crypto.lm2#L26119):**

```lm2
crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
```

**Реализация C:** [monocypher.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-378)

Источник: [monocypher.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-300) · [Адаптер LMX: crypto.lm2:26109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26109)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:300 (monocypher: crypto_poly1305_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-300) · [Адаптер LMX: crypto.lm2:26109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26109)


<a id="method-capi_e861f9254ba496e9"></a>
## `crypto_sha512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `@[]uint8_t` | Буфер для записи 64-байтного хеша SHA-512. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512`](../crypto.lm2#L26656):**

```lm2
crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-304)

Источник: [monocypher-ed25519.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:26647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26647)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:90 (monocypher: crypto_sha512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:26647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26647)


<a id="method-capi_a027cc20a641bf6a"></a>
## `crypto_sha512_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |
| `hash` | `@[]uint8_t` | Буфер для записи 64-байтного хеша SHA-512. † |

```c
void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_final`](../crypto.lm2#L26158):**

```lm2
crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
```

**Реализация C:** [monocypher-ed25519.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-275)

Источник: [monocypher-ed25519.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:26151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:89 (monocypher: crypto_sha512_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:26151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26151)


<a id="method-capi_878bb623edff5862"></a>
## `crypto_sha512_hkdf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `okm` | `@uint8_t` | Буфер для записи полученного выходного ключевого материала. † |
| `okm_size` | `size_t` | Длина или размер данных, на которые ссылается `okm`. † |
| `ikm` | `const: @uint8_t` | Входной ключевой материал, из которого HKDF извлекает псевдослучайный ключ. † |
| `ikm_size` | `size_t` | Длина или размер данных, на которые ссылается `ikm`. † |
| `salt` | `const: @uint8_t` | Байты соли, используемые на этапе извлечения HKDF. † |
| `salt_size` | `size_t` | Длина или размер данных, на которые ссылается `salt`. † |
| `info` | `const: @uint8_t` | Байты контекста приложения, различающие назначения получаемых ключей. † |
| `info_size` | `size_t` | Длина или размер данных, на которые ссылается `info`. † |

```c
void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hkdf`](../crypto.lm2#L26340):**

```lm2
crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
```

**Реализация C:** [monocypher-ed25519.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-399)

Источник: [monocypher-ed25519.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:26322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26322)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Исходник C: monocypher-ed25519.h:109 (monocypher: crypto_sha512_hkdf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:26322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26322)


<a id="method-capi_69de428f899daf0e"></a>
## `crypto_sha512_hkdf_expand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `okm` | `@uint8_t` | Буфер для записи полученного выходного ключевого материала. † |
| `okm_size` | `size_t` | Длина или размер данных, на которые ссылается `okm`. † |
| `prk` | `const: @uint8_t` | Псевдослучайный ключ, полученный на этапе извлечения HKDF. † |
| `prk_size` | `size_t` | Длина или размер данных, на которые ссылается `prk`. † |
| `info` | `const: @uint8_t` | Байты контекста приложения, различающие назначения получаемых ключей. † |
| `info_size` | `size_t` | Длина или размер данных, на которые ссылается `info`. † |

```c
void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hkdf_expand`](../crypto.lm2#L26378):**

```lm2
crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
```

**Реализация C:** [monocypher-ed25519.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-366)

Источник: [monocypher-ed25519.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:26364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26364)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Исходник C: monocypher-ed25519.h:106 (monocypher: crypto_sha512_hkdf_expand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:26364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26364)


<a id="method-capi_cf86fd4fb260b8f1"></a>
## `crypto_sha512_hmac`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hmac` | `@[]uint8_t` | Буфер для записи 64-байтного кода аутентификации HMAC-SHA-512. † |
| `key` | `const: @uint8_t` | Байты секретного ключа, используемого HMAC-SHA-512. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac`](../crypto.lm2#L26674):**

```lm2
crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-354)

Источник: [monocypher-ed25519.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:26661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26661)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:100 (monocypher: crypto_sha512_hmac)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:26661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26661)


<a id="method-capi_05e5221c2744eeae"></a>
## `crypto_sha512_hmac_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `hmac` | `@[]uint8_t` | Буфер для записи 64-байтного кода аутентификации HMAC-SHA-512. † |

```c
void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_final`](../crypto.lm2#L26195):**

```lm2
crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
```

**Реализация C:** [monocypher-ed25519.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-338)

Источник: [monocypher-ed25519.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:26189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26189)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:99 (monocypher: crypto_sha512_hmac_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:26189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26189)


<a id="method-capi_0feee801d7e96315"></a>
## `crypto_sha512_hmac_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `key` | `const: @uint8_t` | Байты секретного ключа, используемого HMAC-SHA-512. † |
| `key_size` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

```c
void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_init`](../crypto.lm2#L26171):**

```lm2
crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
```

**Реализация C:** [monocypher-ed25519.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-315)

Источник: [monocypher-ed25519.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:26163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26163)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:95 (monocypher: crypto_sha512_hmac_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:26163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26163)


<a id="method-capi_9d7fec1b59857b41"></a>
## `crypto_sha512_hmac_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Состояние пошагового вычисления хеша с ключом HMAC-SHA-512. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_hmac_update`](../crypto.lm2#L26184):**

```lm2
crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-332)

Источник: [monocypher-ed25519.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:26175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:97 (monocypher: crypto_sha512_hmac_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:26175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26175)


<a id="method-capi_485f062d722ec821"></a>
## `crypto_sha512_init`

SHA 512 -------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |

```c
void crypto_sha512_init ( crypto_sha512_ctx * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_init`](../crypto.lm2#L26705):**

```lm2
crypto\monocypher\crypto_sha512_init(input_ctx)
```

**Реализация C:** [monocypher-ed25519.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-196)

Источник: [monocypher-ed25519.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699) · [monocypher-ed25519.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:86 (monocypher: crypto_sha512_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699)


<a id="method-capi_6533ea3b35cd76ef"></a>
## `crypto_sha512_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока. † |
| `message` | `const: @uint8_t` | Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации. † |
| `message_size` | `size_t` | Длина или размер данных, на которые ссылается `message`. † |

```c
void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_sha512_update`](../crypto.lm2#L26146):**

```lm2
crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
```

**Реализация C:** [monocypher-ed25519.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-212)

Источник: [monocypher-ed25519.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-87) · [Адаптер LMX: crypto.lm2:26136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26136)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:87 (monocypher: crypto_sha512_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-87) · [Адаптер LMX: crypto.lm2:26136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26136)


<a id="method-capi_4413cc7f1b85b981"></a>
## `crypto_verify16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify16`](../crypto.lm2#L25784):**

```lm2
crypto\monocypher\crypto_verify16(input_a input_b)
```

**Реализация C:** [monocypher.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-160)

Источник: [monocypher.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:70 (monocypher: crypto_verify16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25777)


<a id="method-capi_b5bd910ce5815e10"></a>
## `crypto_verify32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify32`](../crypto.lm2#L25796):**

```lm2
crypto\monocypher\crypto_verify32(input_a input_b)
```

**Реализация C:** [monocypher.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-161)

Источник: [monocypher.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:25789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25789)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:71 (monocypher: crypto_verify32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:25789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25789)


<a id="method-capi_ef1a6a609a38235d"></a>
## `crypto_verify64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |
| `b` | `const: @[]uint8_t` | Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство. † |

**Тип результата LMX:** `int`.

```c
int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`crypto_verify64`](../crypto.lm2#L25808):**

```lm2
crypto\monocypher\crypto_verify64(input_a input_b)
```

**Реализация C:** [monocypher.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-162)

Источник: [monocypher.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:25801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25801)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:72 (monocypher: crypto_verify64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:25801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25801)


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

**Форма вызова [`crypto_wipe`](../crypto.lm2#L25953):**

```lm2
crypto\monocypher\crypto_wipe(input_secret input_size)
```

**Реализация C:** [monocypher.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-164)

Источник: [monocypher.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:25947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:77 (monocypher: crypto_wipe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:25947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25947)


<a id="method-capi_fcbcd438516c5b1d"></a>
## `crypto_x25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `raw_shared_secret` | `@[]uint8_t` | Буфер для исходного 32-байтного общего значения кривой до получения из него ключа. † |
| `your_secret_key` | `const: @[]uint8_t` | 32-байтный секретный скаляр своего участника обмена. † |
| `their_public_key` | `const: @[]uint8_t` | 32-байтная закодированная открытая точка кривой другого участника обмена. † |

```c
void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519`](../crypto.lm2#L26548):**

```lm2
crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
```

**Реализация C:** [monocypher.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1578)

Источник: [monocypher.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-194) · [Адаптер LMX: crypto.lm2:26540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26540)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:194 (monocypher: crypto_x25519)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-194) · [Адаптер LMX: crypto.lm2:26540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26540)

<a id="scenario-monocypher-shared-secret"></a>
**Получить общий секрет у двух участников**

Для двух заданных секретных ключей получим открытые ключи X25519. Каждый участник выполнит обмен со своим секретным и чужим открытым ключом.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherSharedSecret:
    return: int
    run:
        [32]uint8_t: alice
        [32]uint8_t: bob
        [32]uint8_t: alicePublic
        [32]uint8_t: bobPublic
        [32]uint8_t: left
        [32]uint8_t: right
        [32]uint8_t: leftKey
        [32]uint8_t: rightKey
        [32]uint8_t: zero
        size_t: i := 0
        while: i < 32
            alice[i] := i + 1
            bob[i] := 64 - i
            zero[i] := 0
            i += 1
        crypto\crypto_x25519_public_key(@alicePublic[0] @alice[0])
        crypto\crypto_x25519_public_key(@bobPublic[0] @bob[0])
        crypto\crypto_x25519(@left[0] @alice[0] @bobPublic[0])
        crypto\crypto_x25519(@right[0] @bob[0] @alicePublic[0])
        int: ok := crypto\crypto_verify32(@left[0] @right[0]) = 0 && crypto\crypto_verify32(@left[0] @zero[0]) != 0
        crypto\crypto_blake2b(@leftKey[0] 32 @left[0] 32)
        crypto\crypto_blake2b(@rightKey[0] 32 @right[0] 32)
        if: crypto\crypto_verify32(@leftKey[0] @rightKey[0]) != 0
            ok := 0
        crypto\crypto_wipe(@alice[0] 32)
        crypto\crypto_wipe(@bob[0] 32)
        crypto\crypto_wipe(@left[0] 32)
        crypto\crypto_wipe(@right[0] 32)
        crypto\crypto_wipe(@leftKey[0] 32)
        crypto\crypto_wipe(@rightKey[0] 32)
        if: ok = 0 || crypto\crypto_verify32(@alice[0] @zero[0]) != 0
            return: 1
        Standard\puts("monocypher-shared-secret: ok")
        return: 0
```

Обе стороны получают один ненулевой общий секрет, затем одинаковый 32-байтный результат BLAKE2b. Временные секретные данные стираются после сравнения.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1016e58fc612ff24"></a>
## `crypto_x25519_dirty_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `@[]uint8_t` | Буфер для открытой точки кривой, подходящей для обратного отображения Elligator. † |
| `sk` | `const: @[]uint8_t` | Секретный скаляр для вычисления открытого ключа, совместимого с Elligator. † |

```c
void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_dirty_fast`](../crypto.lm2#L26481):**

```lm2
crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
```

**Реализация C:** [monocypher.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2558)

Источник: [monocypher.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-212) · [Адаптер LMX: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:212 (monocypher: crypto_x25519_dirty_fast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-212) · [Адаптер LMX: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)


<a id="method-capi_bff702dac6edc445"></a>
## `crypto_x25519_dirty_small`

"Dirty" версии x25519_public_key(). Используйте с crypto_elligator_rev(). Утечка bit 3 private key.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `@[]uint8_t` | Буфер для открытой точки кривой, подходящей для обратного отображения Elligator. † |
| `sk` | `const: @[]uint8_t` | Секретный скаляр для вычисления открытого ключа, совместимого с Elligator. † |

```c
void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_dirty_small`](../crypto.lm2#L26488):**

```lm2
crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
```

**Реализация C:** [monocypher.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2477)

Источник: [monocypher.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475) · [monocypher.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:211 (monocypher: crypto_x25519_dirty_small)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)


<a id="method-capi_9b94762901977381"></a>
## `crypto_x25519_inverse`

скаляр "division" Используется для OPRF. Имейте в виду, что экспоненциальное ослепление менее безопасно, чем key exchange Диффи-Хеллмана.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blind_salt` | `@[]uint8_t` | Буфер для точки кривой после скалярного деления на закрытый ключ. † |
| `private_key` | `const: @[]uint8_t` | Секретный скаляр, обратный множитель которого применяется к точке кривой. † |
| `curve_point` | `const: @[]uint8_t` | Закодированная точка кривой для деления на закрытый скаляр. † |

```c
void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_inverse`](../crypto.lm2#L26536):**

```lm2
crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
```

**Реализация C:** [monocypher.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2822)

Источник: [monocypher.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-201) · [Адаптер LMX: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526) · [monocypher.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:204 (monocypher: crypto_x25519_inverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526)


<a id="method-capi_ed05323c05397ef7"></a>
## `crypto_x25519_public_key`

key exchange (X-25519) ----------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `public_key` | `@[]uint8_t` | Буфер для 32-байтного открытого ключа X25519, полученного из секретного скаляра. † |
| `secret_key` | `const: @[]uint8_t` | 32-байтный секретный скаляр, из которого получается открытый ключ. † |

```c
void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_public_key`](../crypto.lm2#L26510):**

```lm2
crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Общие секреты не совсем случайны.
Хэшируйте их, чтобы получить фактический общий ключ.

</details>

**Реализация C:** [monocypher.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1589)

Источник: [monocypher.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-187) · [Адаптер LMX: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503) · [monocypher.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-192) · [Адаптер LMX: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:192 (monocypher: crypto_x25519_public_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-192) · [Адаптер LMX: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503)


<a id="method-capi_5ded4ce4c812af2e"></a>
## `crypto_x25519_to_eddsa`

Преобразование в EdDSA

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `eddsa` | `@[]uint8_t` | Буфер для открытого ключа, преобразованного в представление кривой EdDSA. † |
| `x25519` | `const: @[]uint8_t` | Закодированный открытый ключ X25519 для преобразования в EdDSA. † |

```c
void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`crypto_x25519_to_eddsa`](../crypto.lm2#L26460):**

```lm2
crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
```

**Реализация C:** [monocypher.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2389)

Источник: [monocypher.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-198) · [Адаптер LMX: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453) · [monocypher.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:199 (monocypher: crypto_x25519_to_eddsa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453)
