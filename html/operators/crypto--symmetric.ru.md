# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Симметричное шифрование использует общий секретный ключ. Выберите алгоритм и режим, подготовьте ключ и IV или nonce, затем обработайте данные. Потоковые варианты принимают данные частями; финализация завершает состояние выбранного режима.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Шифрование, хеширование, обмен ключами и цифровые подписи. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-symmetric"></a>
## Симметричные шифры

### ChaCha20 и производные ключа

Варианты различаются представлением nonce и счётчика; HChaCha20 получает производный ключ.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `k` | Входной ключ — 32 байта. Функции keygen, напротив, заполняют переданный 32-байтовый буфер. |
| `nonce`, `n` | Monocypher: djb — 8 байт, ietf — 12, x — 24. Libsodium ChaCha20/IETF/XChaCha20 использует те же размеры; Mbed TLS — 12 байт. |
| `ctr`, `ic`, `counter` | Начальный номер 64-байтового блока; 0 начинает поток. Monocypher `ctr` имеет 64 бита у djb/x и 32 у ietf. Libsodium `ic` соответствует варианту; Mbed TLS `counter` — 32 бита. |
| `plain_text`, `cipher_text`, `text_size` | Monocypher читает `text_size` байтов и записывает столько же. `plain_text` = NULL выдаёт ключевой поток. Вход и выход либо совпадают полностью, либо не перекрываются. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `size` | В XOR/crypt/update входное сообщение преобразуется в выходной буфер той же длины; длины — байты. Stream без xor записывает `clen` байтов ключевого потока. В core_hchacha20 параметр `c` имеет отдельную роль константы. |
| HChaCha20: `in`, `out`, `key` / `k`, `c` | `crypto_chacha20_h` получает `in`[16] и `key`[32], записывает `out`[32]; счётчика нет. `crypto_core_hchacha20` использует такие же размеры и дополнительно принимает `c`[16] либо NULL для стандартной константы. |
| `ctx`, `verbose` | В Mbed TLS один `ctx` проходит init → setkey → starts → update → free и сохраняет остаток блока между update. `input`/`output` совпадают полностью либо не перекрываются; `verbose` включает вывод результатов самопроверки. |
| `return` | Monocypher djb/ietf/x возвращает следующий `ctr`: исходный `ctr` + ceil(`text_size` / 64). HChaCha20 записывает результат через `out`. Запросы keybytes/noncebytes возвращают размеры без аргументов. |

Для нового сообщения выбирают новый `nonce` при том же ключе. Monocypher продолжает поток с возвращённого `ctr`; для результата как у одного вызова все промежуточные части должны быть кратны 64 байтам. Эти stream-функции выполняют шифрование без MAC.

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L24050)

  ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 8-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

  **Результат:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_chacha20_djb(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.c:220](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L220) · [monocypher.h:256](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_de3740ee022f0358).

- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L23674)

  HChaCha20 derives a 32-byte output from a 32-byte key and 16-byte input. The XChaCha20 implementation uses it to obtain its subkey before calling ChaCha20.

  **Результат:** No C return value; the result is written to out.

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_chacha20_h(out := input_out; key := input_key; in := input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.c:205](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_3ad2ad99796abd31).

- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L24077)

  ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 12-byte nonce and a 32-bit block counter. A null plain_text requests the raw stream.

  **Результат:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_chacha20_ietf(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.c:279](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L279) · [monocypher.h:262](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_bfa8ba0694e99bdb).

- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L24104)

  XChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 24-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

  **Результат:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_chacha20_x(cipher_text := input_cipher_text; plain_text := input_plain_text; text_size := input_text_size; key := input_key; nonce := input_nonce; ctr := input_ctr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.h:268](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_013c815f79d9dcfb).

- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L3090)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20(out := input_out; in := input_in; k := input_k; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_core_hchacha20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1f3b1bfa47d9649d).

- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6610)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_constbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hchacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_206212b173409fff).

- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6615)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hchacha20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_549267bcd2933f29).

- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6620)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hchacha20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f0894491ba821875).

- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6625)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hchacha20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0d99c88e9a18b73a).

- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L2925)

  ChaCha20 with a 64-bit nonce and a 64-bit counter, as originally designed

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L35) · [crypto_stream_chacha20.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bc64b56d7f4d306c).

- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L2933)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d7242f529a0e2c55).

- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675)

  ChaCha20 with a 96-bit nonce and a 32-bit counter (IETF)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L59) · [crypto_stream_chacha20.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_04fb3d65982a0ea6).

- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2127)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f2bc6d32c93487a0).

- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7680)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9e237a2e9300137).

- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7685)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_012e45976910afea).

- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2689)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f2c83ecd18380a7).

- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L3449)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6855d3d0f9239fd2).

- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7690)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bdc39adb65838817).

- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2118)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c603cdfcc8b93a8).

- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7695)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f98c8ae0ce2057c).

- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7700)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_chacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e56f4f2b10b0379).

- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2698)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a6dce278186bbe7).

- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L3861)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_chacha20.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_08cd364944ae1414).

- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L2967)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xchacha20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8ebc10ecdff6a2d8).

- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7766)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xchacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f7b7e64153d553da).

- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2163)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xchacha20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ceb4864399c58710).

- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7771)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xchacha20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aea88c8a30be51ca).

- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7776)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xchacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9b679bdc788a652f).

- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2734)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xchacha20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_819352fda1fcf165).

- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L3881)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xchacha20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_20679c5c83c220a6).

- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L11981)

  This function encrypts or decrypts data with ChaCha20 and the given key and nonce.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `size` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_crypt(key := input_key; nonce := input_nonce; counter := input_counter; size := input_size; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L157) · [chacha20.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55e8cc6a33d71901).

- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L20994)

  This function releases and clears the specified ChaCha20 context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L67) · [chacha20.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cae57c2f3490572d).

- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L21000)

  This function initializes the specified ChaCha20 context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L50) · [chacha20.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2344b8504c5fb14b).

- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10140)

  The ChaCha20 checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L196) · [chacha20.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1cd551f68f7031fc).

- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14846)

  This function sets the encryption/decryption key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA if ctx or key is NULL.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_setkey(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L78) · [chacha20.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a48325d93201f6e7).

- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14831)

  This function sets the nonce and initial counter value.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA if ctx or nonce is
  NULL.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_starts(ctx := input_ctx; nonce := input_nonce; counter := input_counter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L97) · [chacha20.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7ab7013c4080ff2).

- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L14867)

  This function encrypts or decrypts data.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `size` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_update(ctx := input_ctx; size := input_size; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [chacha20.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L120) · [chacha20.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chacha20.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0e4fd6b3b33bb6e).

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n`, `ic` | Ключ — 32 байта. Salsa20 nonce — 8 байтов, XSalsa20 — 24; `ic` задаёт начальный 64-битный номер 64-байтового блока. |
| `m`, `mlen`, `c`, `clen` | Xor читает `m` и пишет столько же байтов `c`; stream без xor записывает `clen` байтов ключевого потока. |
| Core: `in`, `out`, `c` | Core получает `in`[16] и необязательную константу `c`[16]; `out` имеет 64 байта для Salsa20 и 32 для HSalsa20. NULL в `c` выбирает стандартную константу. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3099)

  version 20080912 D. J. Bernstein Public domain.

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20(out := input_out; in := input_in; k := input_k; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [core_hsalsa20_ref2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/hsalsa20/ref2/core_hsalsa20_ref2.c#L1) · [crypto_core_hsalsa20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1a9a5444b7022c9a).

- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6630)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_constbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hsalsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_82855fe6662d504e).

- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6635)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hsalsa20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e4f35127a90479e).

- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6640)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hsalsa20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6192808ca2fd20fe).

- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6645)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_hsalsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ae86fccd823f1a0).

- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3107)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa20(out := input_out; in := input_in; k := input_k; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_core_salsa20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_18a9331a30457c7f).

- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L3116)

  LCOV_EXCL_START

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012(out := input_out; in := input_in; k := input_k; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [core_salsa_ref.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/salsa/ref/core_salsa_ref.c#L130) · [crypto_core_salsa2012.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d136b21fcc90c73).

- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6675)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_constbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa2012.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb8cb04330182cfd).

- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6680)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa2012.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5090b3a6f7afc523).

- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6685)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa2012.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_321ccd37d9081077).

- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6690)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa2012.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c1ea835dfeb86a2).

- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L3124)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa208(out := input_out; in := input_in; k := input_k; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_core_salsa208.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0adbd05d22354684).

- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6695)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_constbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa208.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_857ea85f2da72f06).

- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6700)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa208.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67710e5f31e5a5ab).

- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6705)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa208.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6247f1886a2a8bc9).

- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6710)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa208.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e38b61f242bf06d).

- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6715)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_constbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0a3c0be5972a7087).

- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6720)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4675867fa2bc66b5).

- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6725)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b9f86283934f5dd5).

- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6730)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_core_salsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fd66b557a475f73f).

- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L2941)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6c2e3e83075b992a).

- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L2950)

  version 20140420 D. J. Bernstein Public domain.

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stream_salsa2012_ref.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c#L1) · [crypto_stream_salsa2012.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_72b7f4ea5564347c).

- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7720)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa2012.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e9ce3af841caef74).

- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2136)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa2012.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b261ded5f138e606).

- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7725)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa2012.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e12a0172e22f536).

- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7730)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa2012.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eecabb60d1829637).

- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2707)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa2012.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b157686558d233bc).

- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L2959)

  LCOV_EXCL_START

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stream_salsa208_ref.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c#L13) · [crypto_stream_salsa208.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7906d9610e000348).

- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7736)

  LCOV_EXCL_START

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stream_salsa208.c:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/stream_salsa208.c#L4) · [crypto_stream_salsa208.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_47edd2f31d67d4c3).

- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2145)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa208.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4df8cba490295d0d).

- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7741)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa208.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a155bdcc4d6a7146).

- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7746)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa208.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_92d2beb187843869).

- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2716)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa208.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_99a03131d0fc3b0d).

- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7751)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61814b008aef9b96).

- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2154)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fb35c69ad7695ce3).

- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7756)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98d478dfe647e7f0).

- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7761)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_salsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bc12eb32e1860a7).

- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2725)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a258c60c035ea761).

- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L3871)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_salsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aaf1bc3caad986ce).

- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L2975)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xsalsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f66d96d5d562ffe9).

- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7781)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xsalsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e7e30a3b856fe0ed).

- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2172)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xsalsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_847fef1b6787e704).

- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7786)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xsalsa20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e2c8a55e1e4e2557).

- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7791)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream_xsalsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d9a5557eb144c791).

- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2752)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xsalsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4a347cd530edef59).

- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L3891)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream_xsalsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0dbc69dc8e510604).

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `out` | `in` содержит исходное двоичное представление IP-адреса или шифротекст; `out` получает преобразованное представление. Направление выбирается encrypt/decrypt. |
| `k`, `t` | `k` — ключ выбранного варианта IPcrypt; ND/NDX encrypt дополнительно получает tweak `t`. Размеры key/input/output/tweak берутся у соответствующих size-функций. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6860)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b591a47b11475341).

- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4750)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_decrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_180b17e032fbbb4d).

- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4757)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_encrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7725907f9c1986f2).

- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6865)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b3397bcf2995b478).

- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1992)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9dbeffaef6d6af8e).

- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4798)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_decrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_908093c40f7c9ee1).

- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4813)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_encrypt(out := input_out; in := input_in; t := input_t; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_79ae2369ce33cd86).

- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6870)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b6cf59d14627927).

- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6875)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48090b2117914d19).

- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2010)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8cbc26f3cf5851d).

- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6880)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d306f5ff7a064a4c).

- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6885)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_tweakbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1056380849142d95).

- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4770)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_decrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c078d34cbb36e4b).

- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4785)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_encrypt(out := input_out; in := input_in; t := input_t; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5848ac0a9e01802c).

- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6890)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_inputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_531e3c5e9099bd8b).

- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6895)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a306db5f91d4c64b).

- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2001)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7816aec9fbf3eee4).

- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6900)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_outputbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a77f84785069214a).

- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6905)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_tweakbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eff7ca2132b0c1fd).

- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6910)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ffb179dc66f4a731).

- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4826)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_decrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2858feb66334b31d).

- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4833)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_encrypt(out := input_out; in := input_in; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_836944de67556f55).

- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6915)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_ipcrypt.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b78a2e4bbc6334bb).

- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2019)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_ipcrypt.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e8b665ff16308ba6).

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n` | Ключ и nonce выбранного libsodium stream primitive; размеры возвращают keybytes и noncebytes. |
| `c`, `clen`, `m`, `mlen` | `crypto_stream` записывает `clen` байтов ключевого потока в `c`; `crypto_stream_xor` читает `m` и записывает `mlen` преобразованных байтов в `c`. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L2916)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream(c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e96bfbf04d6e3d84).

- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7705)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f293857cdcc5cce1).

- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2109)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56570987913717a4).

- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7710)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d05b46461c71c201).

- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7715)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03fe4c3df302fa53).

- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6145)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_stream.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_758f32917bb28931).

- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L2743)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_stream_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_stream.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a6d2bf04cf9b6cf2).

### AES и режимы блочного шифра

Режим задаёт обработку блоков, IV и состояние между частями сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст AES подготавливается ключом: `keybits` = 128, 192 или 256 бит. Для XTS `keybits` = 256 или 512: это два ключа AES. |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `data_unit` | XTS получает 16-байтовый номер единицы данных и обрабатывает `length` от 16 до 2²⁴ байтов. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L14076)

  This function performs an AES-CBC encryption or decryption operation on full blocks.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH
  on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cbc(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1069) · [aes.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_82f7693205ec1a29).

- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L14118)

  This function performs an AES-CFB128 encryption or decryption operation.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb128(ctx := input_ctx; mode := input_mode; length := input_length; iv_off := input_iv_off; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1289) · [aes.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2cea451c30b00df4).

- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L14091)

  This function performs an AES-CFB8 encryption or decryption operation.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb8(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1351) · [aes.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e769ee4d89ffbb02).

- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L14147)

  This function performs an AES-CTR encryption or decryption operation.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ctr(ctx := input_ctx; length := input_length; nc_off := input_nc_off; nonce_counter := input_nonce_counter; stream_block := input_stream_block; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1434) · [aes.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_461e675f1a073c66).

- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L14050)

  This function performs an AES single-block encryption or decryption operation.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ecb(ctx := input_ctx; mode := input_mode; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1021) · [aes.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cafd740030aaebb8).

- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L14172)

  This function performs an AES-OFB (Output Feedback Mode) encryption or decryption operation.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ofb(ctx := input_ctx; length := input_length; iv_off := input_iv_off; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1395) · [aes.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_271050a513a0e30f).

- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L14230)

  This function performs an AES-XTS encryption or decryption operation for an entire XTS data unit.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH if `length` is
  smaller than an AES block in size (16 Bytes) or if \p
  length is larger than 2^20 blocks (16 MiB).

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_xts(ctx := input_ctx; mode := input_mode; length := input_length; data_unit := input_data_unit; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1180) · [aes.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc5f330f87ccbc3b).

- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L20875)

  This function releases and clears the specified AES context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L109) · [aes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bea167a923487409).

- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L20881)

  This function initializes the specified AES context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L99) · [aes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd78d54a4f68c9a5).

- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10305)

  Checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:1814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L1814) · [aes.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6355911b98313bfc).

- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13992)

  This function sets the decryption key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_dec(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L683) · [aes.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16c43cf0c1d82088).

- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14002)

  This function sets the encryption key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_enc(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L572) · [aes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_98dcfbc9bcd87a88).

- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L20892)

  This function releases and clears the specified AES XTS context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L129) · [aes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4f991aaaa405d50f).

- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L20898)

  This function initializes the specified AES XTS context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L119) · [aes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93bd3240f9f178a5).

- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14190)

  This function prepares an XTS context for decryption and sets the decryption key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_dec(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L201) · [aes.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91b5a9f93a16c56f).

- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14201)

  This function prepares an XTS context for encryption and sets the encryption key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_enc(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L180) · [aes.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_63b4be51f715be50).

- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14019)

  Internal AES block decryption function. This is only exposed to allow overriding it using see MBEDTLS_AES_DECRYPT_ALT.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_decrypt(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L941) · [aes.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_439eb0c478ea8d86).

- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14029)

  Internal AES block encryption function. This is only exposed to allow overriding it using MBEDTLS_AES_ENCRYPT_ALT.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_encrypt(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aes.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aes.c#L879) · [aes.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aes.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2230c161b42b3d79).

- [`crypto\runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L5997)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_aesni()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3989f537c8a1c9a).

### ARIA

Контекст хранит ключ ARIA; режим выбирает способ обработки блоков и IV.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст ARIA подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `info` | Описание шифра для проверки, допускает ли он переменный размер IV или ключа. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L14301)

  This function performs an ARIA-CBC encryption or decryption operation on full blocks.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cbc(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L509) · [aria.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b01b7bf9726a40e).

- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L14330)

  This function performs an ARIA-CFB128 encryption or decryption operation.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cfb128(ctx := input_ctx; mode := input_mode; length := input_length; iv_off := input_iv_off; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L560) · [aria.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e5688e2f9083a9c).

- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L14360)

  This function performs an ARIA-CTR encryption or decryption operation.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ctr(ctx := input_ctx; length := input_length; nc_off := input_nc_off; nonce_counter := input_nonce_counter; stream_block := input_stream_block; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L617) · [aria.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3eb4d3122a8ba7ad).

- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L14247)

  This function performs an ARIA single-block encryption or decryption operation.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ecb(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L438) · [aria.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b712ef48deda7271).

- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L20909)

  This function releases and clears the specified ARIA context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L498) · [aria.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bbd42e6898ed0924).

- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L20915)

  This function initializes the specified ARIA context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L492) · [aria.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8c0ec49dcc516ce2).

- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10112)

  Checkup routine.

  **Результат:** `0` on success, or `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L808) · [aria.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_427c6c5c832e5d24).

- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14264)

  This function sets the decryption key.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_dec(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L405) · [aria.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f8ee665a1475546d).

- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14274)

  This function sets the encryption key.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_enc(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [aria.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/aria.c#L344) · [aria.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/aria.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_af1c36bc1c3748bf).

- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L9242)

  This function returns a non-zero value if the IV size for the given cipher is variable.

  **Результат:** Non-zero if the IV size is variable, `0` otherwise.
  `0` if the given pointer is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_iv_size(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L574) · [cipher.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e628d2c2d29ecf36).

- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9249)

  This function returns a non-zero value if the key length for the given cipher is variable.

  **Результат:** Non-zero if the key length is variable, `0` otherwise.
  `0` if the given pointer is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_key_bitlen(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L555) · [cipher.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c23322176225eb9e).

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст Camellia подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L14512)

  Perform a CAMELLIA-CBC buffer encryption/decryption operation.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cbc(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L516) · [camellia.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c299aef477e9f6dd).

- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L14540)

  Perform a CAMELLIA-CFB128 buffer encryption/decryption operation.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cfb128(ctx := input_ctx; mode := input_mode; length := input_length; iv_off := input_iv_off; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L566) · [camellia.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2c9cd82bd5d275f2).

- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L14567)

  Perform a CAMELLIA-CTR buffer encryption/decryption operation.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ctr(ctx := input_ctx; length := input_length; nc_off := input_nc_off; nonce_counter := input_nonce_counter; stream_block := input_stream_block; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L619) · [camellia.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ae42bb16e1d543e).

- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L14487)

  Perform a CAMELLIA-ECB block encryption/decryption operation.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ecb(ctx := input_ctx; mode := input_mode; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L450) · [camellia.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd9a7eed8a22efbb).

- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L20959)

  Clear a CAMELLIA context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L59) · [camellia.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0de4d686df882fe1).

- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L20965)

  Initialize a CAMELLIA context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L51) · [camellia.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19cbd650ea8e6be6).

- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10126)

  Checkup routine

  **Результат:** 0 if successful, or 1 if the test failed

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L859) · [camellia.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e27e9e53b0f35970).

- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14460)

  Perform a CAMELLIA key schedule operation for decryption.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_dec(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L399) · [camellia.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d45527e9f0e1351).

- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14469)

  Perform a CAMELLIA key schedule operation for encryption.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_enc(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [camellia.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/camellia.c#L288) · [camellia.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/camellia.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d26ca577c96e85bb).

### Блочные шифры и общий cipher-контекст

Общий контекст выбирает шифр и его параметры, затем принимает данные и завершает обработку.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `p` | `ctx` — состояние шифра; в PSA `operation` — изменяемое состояние операции, в Mbed TLS — выбор шифрования/расшифрования. `p` — APR pool для создаваемых объектов. |
| `alg`, `cipher_alg`, `cipher_id`, `cipher_info`, `cipher_name`, `cipher_type`, `info`, `mode`, `key_bitlen`, `key_type` | Алгоритм, режим и описание шифра; `key_bitlen` измеряется в битах. `info` и `cipher_info` передают описание выбранного шифра. |
| `key` | Ключ: входные байты в Mbed TLS, идентификатор ключа в PSA или подготовленный объект ключа в APR. |
| `input`, `input_length`, `in`, `inlen`, `ilen`, `output`, `output_size`, `output_length`, `out`, `outlen`, `olen` | Вход и его длина в байтах; выход, его ёмкость и фактическая длина. В APR `out = NULL` запрашивает размер; при `*out = NULL` буфер выделяется из pool. `outlen` получает размер результата или требуемого буфера. |
| `iv`, `iv_len`, `iv_length`, `iv_size`, `blockSize` | `iv` и его длина в байтах. В APR encrypt-init ненулевой `*iv` задаёт `iv`, а `*iv = NULL` запрашивает его генерацию; decrypt-init читает готовый `iv`. `blockSize` получает размер блока в байтах. |
| `ad`, `ad_len`, `tag`, `tag_len`, `taglen` | Дополнительные аутентифицируемые данные и тег, длины — в байтах. Шифрование создаёт тег, расшифрование проверяет переданный тег. |
| `invalid_padding` | Выход `finish_padded`: 0 при корректном padding, все биты единичные при ошибке. |

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L15293)

  This function checks the tag for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305. This must be called after mbedtls_cipher_finish() or mbedtls_cipher_finish_padded().

  **Результат:** `0` on success.
  A specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_check_tag(ctx := input_ctx; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1082) · [cipher.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c26a460c8e5182f0).

- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L15116)

  The generic all-in-one encryption/decryption function, for all ciphers except AEAD constructs.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING on invalid padding
  while decrypting.
  A cipher-specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_crypt(ctx := input_ctx; iv := input_iv; iv_len := input_iv_len; input := input_input; ilen := input_ilen; output := input_output; olen := input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.c:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1332) · [cipher.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d68df717b8acc142).

- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15316)

  The generic cipher finalization function. If data still needs to be flushed from an incomplete block, the data contained in it is padded to the size of the last block, and written to the `output` buffer.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING on invalid padding
  while decrypting. Note that invalid-padding errors
  should be handled carefully; see the warning above.
  A cipher-specific error code on failure.

  **Фрагмент исходного примера:**

  ```c
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  p += tag_len;

  olen = p - out;
  print_buf("out", out, olen);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L970) · [cipher.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12f978ee0e7dce9c).

- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L15341)

  The generic cipher finalization function. If data still needs to be flushed from an incomplete block, the data contained in it is padded to the size of the last block, and written to the `output` buffer.

  **Результат:** `0` on success.
  Also `0` for decryption with invalid padding.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  A cipher-specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_finish_padded(ctx := input_ctx; output := input_output; olen := input_olen; invalid_padding := input_invalid_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1014) · [cipher.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad00e3a4a288801b).

- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L21047)

  This function frees and clears the cipher-specific context of `ctx.` Freeing `ctx` itself remains the responsibility of the caller.

  **Фрагмент исходного примера:**

  ```c
                       iv2, sizeof(iv2), add_data2, sizeof(add_data2),
                       msg2_part1, sizeof(msg2_part1),
                       msg2_part2, sizeof(msg2_part2)));

  exit:
      mbedtls_cipher_free(&ctx);

      return ret;
  }


  /*
   * Main function
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L600) · [cipher.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5f4f7a6546379d0d).

- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L9196)

  This function returns the block size of the given cipher in bytes.

  **Результат:** The block size of the underlying cipher.
  `1` if the cipher is a stream cipher.
  `0` if `ctx` has not been initialized.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_block_size(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L675) · [cipher.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_778debfdc02875d6).

- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L9142)

  This function returns the mode of operation for the cipher. For example, MBEDTLS_MODE_CBC.

  **Результат:** The mode of operation.
  #MBEDTLS_MODE_NONE if `ctx` has not been initialized.

  **Фрагмент исходного примера:**

  ```c
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
                           : "???";

      printf("%s, %d, %s, %u\n",
             ciph, key_bits, mode_str, (unsigned) tag_len);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L695) · [cipher.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_49bcac531bfceebd).

- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L9177)

  This function returns the size of the IV or nonce of the cipher, in Bytes.

  **Результат:** The recommended IV size if no IV has been set.
  `0` for ciphers not using an IV or a nonce.
  The actual size if an IV has been set.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_iv_size(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L714) · [cipher.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3aa2417f793de706).

- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9184)

  This function returns the key length of the cipher.

  **Результат:** The key length of the cipher in bits.
  #MBEDTLS_KEY_LENGTH_NONE if `ctx` has not been
  initialized.

  **Фрагмент исходного примера:**

  ```c
      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  }

  /*
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L776) · [cipher.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L785)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cdc0d9d0fb3c8982).

- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9131)

  This function returns the name of the given cipher as a string.

  **Результат:** The name of the cipher.
  NULL if `ctx` has not been not initialized.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_name(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L757) · [cipher.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4426f7d2807b17c2).

- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L9165)

  This function returns the operation of the given cipher.

  **Результат:** The type of operation: #MBEDTLS_ENCRYPT or #MBEDTLS_DECRYPT.
  #MBEDTLS_OPERATION_NONE if `ctx` has not been initialized.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_operation(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L796) · [cipher.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e6a007ed0a52479).

- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9153)

  This function returns the type of the given cipher.

  **Результат:** The type of the cipher.
  #MBEDTLS_CIPHER_NONE if `ctx` has not been initialized.

  **Фрагмент исходного примера:**

  ```c
   * All of this information was present in the command line argument, but his
   * function demonstrates how each piece can be recovered from (ctx, tag_len).
   */
  static void aead_info(const mbedtls_cipher_context_t *ctx, size_t tag_len)
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L739) · [cipher.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b179796b1a2fc1d).

- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9083)

  This function retrieves the cipher-information structure associated with the given cipher name.

  **Результат:** The cipher information structure associated with the
  given `cipher_name.`
  `NULL` if the associated cipher information is not found.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_string(cipher_name := input_cipher_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L392) · [cipher.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_82bd8495eadeb6ba).

- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9288)

  This function retrieves the cipher-information structure associated with the given cipher type.

  **Результат:** The cipher information structure associated with the
  given `cipher_type.`
  `NULL` if the associated cipher information is not found.

  **Фрагмент исходного примера:**

  ```c
          return MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA;
      }

      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L405) · [cipher.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dcf590484b53af57).

- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L10627)

  This function retrieves the cipher-information structure associated with the given cipher ID, key size and mode.

  **Результат:** The cipher information structure associated with the
  given `cipher_id.`
  `NULL` if the associated cipher information is not found.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_values(cipher_id := input_cipher_id; key_bitlen := input_key_bitlen; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L417) · [cipher.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_988219325a09d819).

- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L9260)

  This function returns the block size of the given cipher info structure in bytes.

  **Результат:** The block size of the cipher.
  `1` if the cipher is a stream cipher.
  `0` if `info` is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_block_size(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L535) · [cipher.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1357dd5b052c4a1).

- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L9267)

  This function returns the size of the IV or nonce for the cipher info structure, in bytes.

  **Результат:** The recommended IV size.
  `0` for ciphers not using an IV or a nonce.
  `0` if `info` is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_iv_size(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L515) · [cipher.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e7dab7c64b802dd).

- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9275)

  Retrieve the key size for a cipher info structure.

  **Результат:** The key length in bits.
  For variable-sized ciphers, this is the default length.
  For DES, this includes the parity bits.
  `0` if `info` is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_key_bitlen(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L473) · [cipher.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_016a51ae39592fb4).

- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L9220)

  Retrieve the operation mode for a cipher info structure.

  **Результат:** The cipher mode (`MBEDTLS_MODE_xxx`).
  #MBEDTLS_MODE_NONE if `info` is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_mode(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L454) · [cipher.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6379cbfd616f30cb).

- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9209)

  Retrieve the human-readable name for a cipher info structure.

  **Результат:** The cipher name, which is a human readable string,
  with static storage duration.
  `NULL` if `info` is `NULL.`

  **Фрагмент исходного примера:**

  ```c
   */
  static void aead_info(const mbedtls_cipher_context_t *ctx, size_t tag_len)
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
                           : "???";

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L494) · [cipher.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2baa5c43db5e7dc3).

- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9231)

  Retrieve the identifier for a cipher info structure.

  **Результат:** The full cipher identifier (`MBEDTLS_CIPHER_xxx`).
  #MBEDTLS_CIPHER_NONE if `info` is `NULL.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_type(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L435) · [cipher.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00ce75ae59fe2d2e).

- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L21053)

  This function initializes a `ctx` as NONE.

  **Фрагмент исходного примера:**

  ```c
  int ret = 0;

  mbedtls_cipher_context_t ctx;
  size_t tag_len;

  mbedtls_cipher_init(&ctx);

  CHK(aead_prepare(info, &ctx, &tag_len));

  aead_info(&ctx, tag_len);

  CHK(aead_encrypt(&ctx, tag_len,
                   iv1, sizeof(iv1), add_data1, sizeof(add_data1),
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L593) · [cipher.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5405aee85c4e6ff5).

- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L20611)

  This function retrieves the list of ciphers supported by the generic cipher module.

  **Результат:** A statically-allocated array of cipher identifiers
  of type cipher_type_t. The last entry is zero.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_list()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [cipher.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L377) · [cipher.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d1ae7bfb2d41dbd7).

- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L21036)

  This function resets the cipher state.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.

  **Фрагмент исходного примера:**

  ```c
  #define MAX_TAG_LENGTH 16
      unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
      unsigned char *p = out;

      CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
      CHK(mbedtls_cipher_reset(ctx));
      CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
      CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
      p += olen;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L883) · [cipher.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L916)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d501e3ac9f4d9ec).

- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L15258)

  This function sets the initialization vector (IV) or nonce.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.

  **Фрагмент исходного примера:**

  ```c
      size_t olen;
  #define MAX_TAG_LENGTH 16
      unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
      unsigned char *p = out;

      CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
      CHK(mbedtls_cipher_reset(ctx));
      CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
      CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L855) · [cipher.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_58779f49ed6ac044).

- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L15390)

  This function sets the padding mode, for cipher modes that use padding.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE
  if the selected padding mode is not supported.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA if the cipher mode
  does not support padding.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_set_padding_mode(ctx := input_ctx; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L836) · [cipher.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0644fe4935f7f8e2).

- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15208)

  This function sets the key to use with the given context.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  A cipher-specific error code on failure.

  **Фрагмент исходного примера:**

  ```c
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  }

  /*
   * Print out some information.
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L814) · [cipher.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c8ce7dbff99b5d37).

- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15037)

  This function prepares a cipher context for use with the given cipher primitive.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED if allocation of the
  cipher-specific context fails.

  **Фрагмент исходного примера:**

  ```c
          puts(usage);
          return MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA;
      }

      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L612) · [cipher.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5afa9db0ac1f81d8).

- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L15056)

  This function initializes a cipher context for PSA-based use with the given cipher primitive.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED if allocation of the
  cipher-specific context fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setup_psa(ctx := input_ctx; cipher_info := input_cipher_info; taglen := input_taglen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L643) · [cipher.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68cf3c1d31798689).

- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L15084)

  The generic cipher update function. It encrypts or decrypts using the given cipher context. Writes as many block-sized blocks of data as possible to output. Any data that cannot be written immediately is either added to the next block, or flushed when mbedtls_cipher_finish() or mbedtls_cipher_finish_padded() is called. Exception: For MBEDTLS_MODE_ECB, expects a single block in size. For example, 16 Bytes for AES.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE on an
  unsupported mode for a cipher.
  A cipher-specific error code on failure.

  **Фрагмент исходного примера:**

  ```c
  unsigned char *p = out;

  CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
  CHK(mbedtls_cipher_reset(ctx));
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  p += tag_len;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L935) · [cipher.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_083dd5f2ce287d85).

- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L15225)

  This function adds additional data for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305.

  **Результат:** `0` on success.
  A specific error code on failure.

  **Фрагмент исходного примера:**

  ```c
  unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
  unsigned char *p = out;

  CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
  CHK(mbedtls_cipher_reset(ctx));
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L919) · [cipher.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d7b6f697badda5b).

- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L15374)

  This function writes a tag for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305. This must be called after mbedtls_cipher_finish() or mbedtls_cipher_finish_padded().

  **Результат:** `0` on success.
  A specific error code on failure.

  **Фрагмент исходного примера:**

  ```c
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
      p += tag_len;

      olen = p - out;
      print_buf("out", out, olen);

  exit:
      return ret;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [cipher.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1062) · [cipher.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb9f563a19685326).

- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L13812)

  Tell if PSA is ready for this cipher.

  **Результат:** 1 if the PSA can handle `cipher_alg`, 0 otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_can_do_cipher(key_type := input_key_type; cipher_alg := input_cipher_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L782) · [crypto_extra.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e76845ff367ff0c).

- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21742)

  Abort a cipher operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_abort(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2027) · [crypto.h:2052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d8d43102a6a6bd0).

- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13313)

  Decrypt a message using a symmetric cipher.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1641) · [crypto.h:1680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1680)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d17218fc232a490).

- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19509)

  Set the key for a multipart symmetric decryption operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt_setup(operation := input_operation; key := input_key; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1791) · [crypto.h:1850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_325aff741c88a7be).

- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13335)

  Encrypt a message using a symmetric cipher.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1594) · [crypto.h:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6f2991f788df8c86).

- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19527)

  Set the key for a multipart symmetric encryption operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt_setup(operation := input_operation; key := input_key; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1728) · [crypto.h:1787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ed99954391c9975).

- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19576)

  Finish encrypting or decrypting a message in a cipher operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The total input size passed to this operation is not valid for
  this particular algorithm. For example, the algorithm is a based
  on block cipher and requires a whole number of blocks, but the
  total input size is not a multiple of the block size.
  #PSA_ERROR_INVALID_PADDING
  This is a decryption operation for an algorithm that includes
  padding, and the ciphertext does not contain valid padding.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with an IV set
  if required for the algorithm), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_finish(operation := input_operation; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1977) · [crypto.h:2022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0aa5a005dd92a45).

- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L19550)

  Generate an IV for a symmetric encryption operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `iv` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with no IV set),
  or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_generate_iv(operation := input_operation; iv := input_iv; iv_size := input_iv_size; iv_length := input_iv_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1854) · [crypto.h:1888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_98aeb11187970db1).

- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20692)

  Return an initial value for a cipher operation object.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1724) · [crypto.h:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1726)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7a36fee4801cd2d).

- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L19484)

  Set the IV for a symmetric encryption or decryption operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The size of `iv` is not acceptable for the chosen algorithm,
  or the chosen algorithm does not use an IV.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active cipher
  encrypt operation, with no IV set), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_set_iv(operation := input_operation; iv := input_iv; iv_length := input_iv_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1893) · [crypto.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_045e22e0f0cba5bf).

- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L19462)

  Encrypt or decrypt a message fragment in an active cipher operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with an IV set
  if required for the algorithm), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_cipher_update(operation := input_operation; input := input_input; input_length := input_input_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1933) · [crypto.h:1970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89610bd35ae5e94f).

- [`crypto\crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L338)

  Clean encryption / decryption context.

  **Результат:** Returns APR_ENOTIMPL if not supported.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_cleanup(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L475) · [apr_crypto.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dc907dbef6cca061).

- [`crypto\crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L100)

  Decrypt data provided by in, write it to out.

  **Результат:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
  not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_decrypt(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L432) · [apr_crypto.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_569a026a2aa8cecc).

- [`crypto\crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L129)

  Decrypt final data block, write it to out.

  **Результат:** APR_ECRYPT if an error occurred.
  APR_EPADDING if padding was enabled and the block was incorrectly
  formatted.
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_finish(out := input_out; outlen := input_outlen; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L454) · [apr_crypto.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_468ea2c610d6aff7).

- [`crypto\crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L212)

  Initialise a context for decrypting arbitrary data using the given key.

  **Результат:** Returns APR_ENOIV if an initialisation vector is required but not specified.
  Returns APR_EINIT if the backend failed to initialise the context. Returns
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_init(ctx := input_ctx; blockSize := input_blockSize; iv := input_iv; key := input_key; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L415) · [apr_crypto.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_35829cc15b231c92).

- [`crypto\crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L111)

  Encrypt data provided by in, write it to out.

  **Результат:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
  not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_encrypt(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L372) · [apr_crypto.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_241950f06d7beae7).

- [`crypto\crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L140)

  Encrypt final data block, write it to out.

  **Результат:** APR_ECRYPT if an error occurred.
  APR_EPADDING if padding was enabled and the block was incorrectly
  formatted.
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_finish(out := input_out; outlen := input_outlen; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L394) · [apr_crypto.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_57b358449166ca40).

- [`crypto\crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L191)

  Initialise a context for encrypting arbitrary data using the given key.

  **Результат:** Returns APR_ENOIV if an initialisation vector is required but not specified.
  Returns APR_EINIT if the backend failed to initialise the context. Returns
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_init(ctx := input_ctx; iv := input_iv; key := input_key; blockSize := input_blockSize; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L352) · [apr_crypto.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3786d98a675ecaa6).

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key` | DES использует ключ из 8 байт; 2-`key` Triple DES — `key`[16], 3-`key` — `key`[24]. Setkey подготавливает context к encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB обрабатывает 8 байтов; CBC получает `length`, кратную 8, и изменяемый `iv`[8]. `mode` выбирает направление. |
| `SK`, `verbose` | Низкоуровневый setkey записывает schedule в `SK`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15609)

  3DES-CBC buffer encryption/decryption

  **Результат:** 0 if successful, or MBEDTLS_ERR_DES_INVALID_INPUT_LENGTH

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_cbc(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L321) · [des.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dd23677cfb29aefc).

- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15565)

  3DES-ECB block encryption/decryption

  **Результат:** 0 if successful

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_ecb(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L302) · [des.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e7059e8ef9a328bd).

- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21080)

  Clear Triple-DES context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L102) · [des.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7dc90e8e7708e275).

- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21086)

  Initialize Triple-DES context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L91) · [des.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a2bce947d6edf41e).

- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15579)

  Triple-DES key schedule (112-bit, decryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_dec(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L204) · [des.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_907770f0981a5656).

- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15587)

  Triple-DES key schedule (112-bit, encryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_enc(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L188) · [des.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_34586ce921fb7f56).

- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15541)

  Triple-DES key schedule (168-bit, decryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_dec(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L236) · [des.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02c1e63c8fdb90f5).

- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15549)

  Triple-DES key schedule (168-bit, encryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_enc(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L220) · [des.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_229cbe434f3ec066).

- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15668)

  DES-CBC buffer encryption/decryption

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_cbc(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L271) · [des.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_009465f4070500e7).

- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15625)

  DES-ECB block encryption/decryption

  **Результат:** 0 if successful

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_ecb(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L252) · [des.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d81a5e1347a6a7f).

- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L21096)

  Clear DES context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L80) · [des.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f4b3eb52fe7bb706).

- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L21102)

  Initialize DES context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L69) · [des.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e29412e78e09478).

- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L9798)

  Check that key parity on the given key is odd.

  **Результат:** 0 is parity was ok, 1 if parity was not correct.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_key_parity(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/des.c#L321) · [des.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6dab15e1dc48b479).

- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L9805)

  Check that key is not a weak or semi-weak DES key

  **Результат:** 0 if no weak key was found, 1 if a weak key was identified.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_weak(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L144) · [des.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bb7e243644fc8284).

- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L9815)

  Set key parity on the given key to odd.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_set_parity(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L113) · [des.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8645e35c3965a0e6).

- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312)

  Checkup routine

  **Результат:** 0 if successful, or 1 if the test failed

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/des.c#L831) · [des.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e7511bfd0c09f6e).

- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L12145)

  Internal function for key expansion. (Only exposed to allow overriding it, see MBEDTLS_DES_SETKEY_ALT)

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey(SK := input_SK; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L354) · [des.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac827f391b4c7af5).

- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15639)

  DES key schedule (56-bit, decryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_dec(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L173) · [des.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89987a4d8ec29086).

- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15647)

  DES key schedule (56-bit, encryption)

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_enc(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [des.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L158) · [des.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/des.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a09e28d08e980d39).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`oid` — ASN.1 object identifier; `cipher_alg` принимает соответствующий mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10483)

  Translate encryption algorithm OID into cipher_type

  **Результат:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_cipher_alg(oid := input_oid; cipher_alg := input_cipher_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [oid.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L697) · [oid.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_13cf316e51bfea61).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
