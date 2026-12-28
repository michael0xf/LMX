# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `crypto`.

Симметричное шифрование использует общий секретный ключ. Выберите алгоритм и режим, подготовьте ключ и IV или nonce, затем обработайте данные. Потоковые варианты принимают данные частями; финализация завершает состояние выбранного режима.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25604) | Шифрование, хеширование, обмен ключами и цифровые подписи. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L6) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`crypto.crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26010)

  ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 8-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26010):**

  ```lm2
  crypto.monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220)

  Источник: [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220) · [monocypher.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-256) · [LMX adapter: crypto.lm2:25989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25989)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_de3740ee022f0358).

  <a id="reading-method-capi_de3740ee022f0358"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26308)

  HChaCha20 получает выходной byte 32 из байтового ключа 32 и входного byte 16. Реализация XChaCha20 использует его для получения подраздела перед вызовом ChaCha20.

  **Результат:** Нет return value C; результат записывается в out.

  **Форма вызова [`crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26308):**

  ```lm2
  crypto.monocypher\crypto_chacha20_h(input_out input_key input_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это специализированная конструкция, а не хеш общего назначения. См. [официальный раздел использования HChaCha20](https://monocypher.org/manual/chacha20), чтобы узнать об использовании по назначению.

  </details>

  **Реализация C:** [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

  Источник: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_3ad2ad99796abd31).

  <a id="reading-method-capi_3ad2ad99796abd31"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25984)

  ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 12-byte и счетчик блоков 32-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25984):**

  ```lm2
  crypto.monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279)

  Источник: [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279) · [monocypher.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-262) · [LMX adapter: crypto.lm2:25963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25963)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_bfa8ba0694e99bdb).

  <a id="reading-method-capi_bfa8ba0694e99bdb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26036)

  XChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 24-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26036):**

  ```lm2
  crypto.monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288)

  Источник: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-268) · [LMX adapter: crypto.lm2:26015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26015)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_013c815f79d9dcfb).

  <a id="reading-method-capi_013c815f79d9dcfb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L3874)

  **Форма вызова [`crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L3874):**

  ```lm2
  crypto.libsodium\crypto_core_hchacha20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_hchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-17)

  Источник: [crypto_core_hchacha20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1f3b1bfa47d9649d).

  <a id="reading-method-capi_1f3b1bfa47d9649d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6814)

  **Форма вызова [`crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6814):**

  ```lm2
  crypto.libsodium\crypto_core_hchacha20_constbytes()
  ```

  **Реализация C:** [core_hchacha20.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-90)

  Источник: [crypto_core_hchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_206212b173409fff).

  <a id="reading-method-capi_206212b173409fff"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6819)

  **Форма вызова [`crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6819):**

  ```lm2
  crypto.libsodium\crypto_core_hchacha20_inputbytes()
  ```

  **Реализация C:** [core_hchacha20.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-78)

  Источник: [crypto_core_hchacha20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_549267bcd2933f29).

  <a id="reading-method-capi_549267bcd2933f29"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6824)

  **Форма вызова [`crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6824):**

  ```lm2
  crypto.libsodium\crypto_core_hchacha20_keybytes()
  ```

  **Реализация C:** [core_hchacha20.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-84)

  Источник: [crypto_core_hchacha20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0894491ba821875).

  <a id="reading-method-capi_f0894491ba821875"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6829)

  **Форма вызова [`crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6829):**

  ```lm2
  crypto.libsodium\crypto_core_hchacha20_outputbytes()
  ```

  **Реализация C:** [core_hchacha20.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-72)

  Источник: [crypto_core_hchacha20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0d99c88e9a18b73a).

  <a id="reading-method-capi_0d99c88e9a18b73a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L5658)

  ChaCha20 с одноразовым номером 64 и счетчиком 64, как это было изначально задумано.

  **Форма вызова [`crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L5658):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-60)

  Источник: [crypto_stream_chacha20.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [crypto_stream_chacha20.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bc64b56d7f4d306c).

  <a id="reading-method-capi_bc64b56d7f4d306c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L5668)

  **Форма вызова [`crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L5668):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-126)

  Источник: [crypto_stream_chacha20.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-75) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d7242f529a0e2c55).

  <a id="reading-method-capi_d7242f529a0e2c55"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7879)

  ChaCha20 с одноразовым номером 96 и счетчиком 32 (IETF)

  **Форма вызова [`crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7879):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_keybytes()
  ```

  <a id="worked-capi_04fb3d65982a0ea6"></a>
  **Пример на LMX · `crypto_stream_chacha20_ietf_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_chacha20_ietf_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_stream_chacha20_ietf_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [stream_chacha20.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-44)

  Источник: [crypto_stream_chacha20.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-59) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_stream_chacha20.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_04fb3d65982a0ea6).

  <a id="reading-method-capi_04fb3d65982a0ea6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8635)

  **Форма вызова [`crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8635):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_keygen(input_k)
  ```

  **Реализация C:** [stream_chacha20.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-160)

  Источник: [crypto_stream_chacha20.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-93) · [LMX adapter: crypto.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8630) · [stream_chacha20.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f2bc6d32c93487a0).

  <a id="reading-method-capi_f2bc6d32c93487a0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7884)

  **Форма вызова [`crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7884):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_messagebytes_max()
  ```

  **Реализация C:** [stream_chacha20.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-54)

  Источник: [crypto_stream_chacha20.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c9e237a2e9300137).

  <a id="reading-method-capi_c9e237a2e9300137"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7889)

  **Форма вызова [`crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7889):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_noncebytes()
  ```

  **Реализация C:** [stream_chacha20.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-49)

  Источник: [crypto_stream_chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-67) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_012e45976910afea).

  <a id="reading-method-capi_012e45976910afea"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4381)

  **Форма вызова [`crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4381):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-149)

  Источник: [crypto_stream_chacha20.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-80) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f2c83ecd18380a7).

  <a id="reading-method-capi_7f2c83ecd18380a7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4600)

  **Форма вызова [`crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4600):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_ietf_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-136)

  Источник: [crypto_stream_chacha20.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-86) · [LMX adapter: crypto.lm2:4583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4583) · [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6855d3d0f9239fd2).

  <a id="reading-method-capi_6855d3d0f9239fd2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7894)

  **Форма вызова [`crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7894):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_keybytes()
  ```

  **Реализация C:** [stream_chacha20.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-28)

  Источник: [crypto_stream_chacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bdc39adb65838817).

  <a id="reading-method-capi_bdc39adb65838817"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8625)

  **Форма вызова [`crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8625):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_keygen(input_k)
  ```

  **Реализация C:** [stream_chacha20.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-166)

  Источник: [crypto_stream_chacha20.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-56) · [LMX adapter: crypto.lm2:8620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8620) · [stream_chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c603cdfcc8b93a8).

  <a id="reading-method-capi_1c603cdfcc8b93a8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7899)

  **Форма вызова [`crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7899):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_messagebytes_max()
  ```

  **Реализация C:** [stream_chacha20.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-38)

  Источник: [crypto_stream_chacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2f98c8ae0ce2057c).

  <a id="reading-method-capi_2f98c8ae0ce2057c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7904)

  **Форма вызова [`crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7904):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_noncebytes()
  ```

  **Реализация C:** [stream_chacha20.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-33)

  Источник: [crypto_stream_chacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e56f4f2b10b0379).

  <a id="reading-method-capi_3e56f4f2b10b0379"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4392)

  **Форма вызова [`crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4392):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-82)

  Источник: [crypto_stream_chacha20.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a6dce278186bbe7).

  <a id="reading-method-capi_9a6dce278186bbe7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4622)

  **Форма вызова [`crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4622):**

  ```lm2
  crypto.libsodium\crypto_stream_chacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-70)

  Источник: [crypto_stream_chacha20.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-49) · [LMX adapter: crypto.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4605) · [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_08cd364944ae1414).

  <a id="reading-method-capi_08cd364944ae1414"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L5710)

  **Форма вызова [`crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L5710):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-29)

  Источник: [crypto_stream_xchacha20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8ebc10ecdff6a2d8).

  <a id="reading-method-capi_8ebc10ecdff6a2d8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7970)

  **Форма вызова [`crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7970):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_keybytes()
  ```

  **Реализация C:** [stream_xchacha20.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-11)

  Источник: [crypto_stream_xchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f7b7e64153d553da).

  <a id="reading-method-capi_f7b7e64153d553da"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8675)

  **Форма вызова [`crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8675):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_keygen(input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-65)

  Источник: [crypto_stream_xchacha20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:8670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8670) · [stream_xchacha20.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ceb4864399c58710).

  <a id="reading-method-capi_ceb4864399c58710"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7975)

  **Форма вызова [`crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7975):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_messagebytes_max()
  ```

  **Реализация C:** [stream_xchacha20.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-23)

  Источник: [crypto_stream_xchacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aea88c8a30be51ca).

  <a id="reading-method-capi_aea88c8a30be51ca"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980)

  **Форма вызова [`crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_noncebytes()
  ```

  **Реализация C:** [stream_xchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-17)

  Источник: [crypto_stream_xchacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9b679bdc788a652f).

  <a id="reading-method-capi_9b679bdc788a652f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4436)

  **Форма вызова [`crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4436):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-57)

  Источник: [crypto_stream_xchacha20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_819352fda1fcf165).

  <a id="reading-method-capi_819352fda1fcf165"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4646)

  **Форма вызова [`crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4646):**

  ```lm2
  crypto.libsodium\crypto_stream_xchacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-45)

  Источник: [crypto_stream_xchacha20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4605) · [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_20679c5c83c220a6).

  <a id="reading-method-capi_20679c5c83c220a6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L10580)

  Эта function шифрует или дешифрует данные с помощью ChaCha20, заданного ключа и одноразового номера.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `size` приведет к переносу счетчика битовых блоков 32.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L10580):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_crypt(input_key input_nonce input_counter input_size input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поскольку ChaCha20 является потоковым шифром, для шифрования и дешифрования данных используется одна и та же операция.

  предупреждение: никогда не следует использовать одну и ту же пару (ключ, одноразовый номер) более одного раза. Это void даст какие-либо гарантии конфиденциальности для сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  Примечание. pointer `input` и `output` должны быть либо равными, либо указывать на неперекрывающиеся buffer.

  </details>

  **Реализация C:** [chacha20.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-311)

  Источник: [chacha20.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-157) · [LMX adapter: crypto.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10562) · [chacha20.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-188) · [LMX adapter: crypto.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55e8cc6a33d71901).

  <a id="reading-method-capi_55e8cc6a33d71901"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L21830)

  Эта function освобождает и очищает указанный context ChaCha20.

  **Форма вызова [`mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L21830):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированный context.

  </details>

  **Реализация C:** [chacha20.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-158)

  Источник: [chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-67) · [LMX adapter: crypto.lm2:21824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21824) · [chacha20.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-76) · [LMX adapter: crypto.lm2:21824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cae57c2f3490572d).

  <a id="reading-method-capi_cae57c2f3490572d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L21836)

  Эта function инициализирует указанный context ChaCha20.

  **Форма вызова [`mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L21836):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  Обычно за ним следуют вызовы mbedtls_chacha20_setkey() и mbedtls_chacha20_starts(), затем один или несколько вызовов `mbedtls_chacha20_update`() и, наконец, mbedtls_chacha20_free().

  </details>

  **Реализация C:** [chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-149)

  Источник: [chacha20.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-50) · [LMX adapter: crypto.lm2:21824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21824) · [chacha20.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-65) · [LMX adapter: crypto.lm2:21824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2344b8504c5fb14b).

  <a id="reading-method-capi_2344b8504c5fb14b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10077)

  Процедура проверки ChaCha20.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10077):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_self_test(input_verbose)
  ```

  **Реализация C:** [chacha20.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-526)

  Источник: [chacha20.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-196) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [chacha20.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-202) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1cd551f68f7031fc).

  <a id="reading-method-capi_1cd551f68f7031fc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14372)

  Эта function устанавливает ключ шифрования/дешифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если ctx или ключ — NULL.

  **Форма вызова [`mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14372):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_setkey(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_chacha20_starts(), чтобы установить одноразовый номер перед началом шифрования/дешифрования данных с помощью mbedtls_chacha_update().

  Примечание. После использования этой function необходимо также вызвать

  </details>

  **Реализация C:** [chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-165)

  Источник: [chacha20.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-78) · [LMX adapter: crypto.lm2:14362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14362) · [chacha20.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-94) · [LMX adapter: crypto.lm2:14362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a48325d93201f6e7).

  <a id="reading-method-capi_a48325d93201f6e7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14357)

  Эта function устанавливает nonce и начальное значение счетчика.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если ctx или nonce равен NULL.

  **Форма вызова [`mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14357):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_starts(input_ctx input_nonce input_counter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. context ChaCha20 можно повторно использовать с тем же ключом, вызвав эту function для изменения nonce.

  предупреждение: вы никогда не должны использовать один и тот же nonce дважды с одним и тем же ключом.
  Это void даст какие-либо гарантии конфиденциальности для сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  </details>

  **Реализация C:** [chacha20.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-187)

  Источник: [chacha20.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-97) · [LMX adapter: crypto.lm2:14345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14345) · [chacha20.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-116) · [LMX adapter: crypto.lm2:14345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7ab7013c4080ff2).

  <a id="reading-method-capi_f7ab7013c4080ff2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L14393)

  Эта function шифрует или расшифровывает данные.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `size` приведет к переносу счетчика битовых блоков 32.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L14393):**

  ```lm2
  crypto.mbedtls\mbedtls_chacha20_update(input_ctx input_size input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поскольку ChaCha20 является потоковым шифром, для шифрования и дешифрования данных используется одна и та же операция.

  mbedtls_chacha20_starts() необходимо вызвать хотя бы один раз, чтобы настроить context, прежде чем эту function можно будет вызвать.

  Примечание. pointer `input` и `output` должны быть либо равными, либо указывать на неперекрывающиеся buffer.

  примечание: `mbedtls_chacha20_setkey`() и
  Примечание. Эту function можно вызывать несколько раз подряд, чтобы по частям зашифровать расшифрованные данные с помощью одного и того же ключа и одноразового номера.

  </details>

  **Реализация C:** [chacha20.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-252)

  Источник: [chacha20.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-120) · [LMX adapter: crypto.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14377) · [chacha20.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-152) · [LMX adapter: crypto.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d0e4fd6b3b33bb6e).

  <a id="reading-method-capi_d0e4fd6b3b33bb6e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n`, `ic` | Ключ — 32 байта. Salsa20 nonce — 8 байтов, XSalsa20 — 24; `ic` задаёт начальный 64-битный номер 64-байтового блока. |
| `m`, `mlen`, `c`, `clen` | Xor читает `m` и пишет столько же байтов `c`; stream без xor записывает `clen` байтов ключевого потока. |
| Core: `in`, `out`, `c` | Core получает `in`[16] и необязательную константу `c`[16]; `out` имеет 64 байта для Salsa20 и 32 для HSalsa20. NULL в `c` выбирает стандартную константу. |

- [`crypto.crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3883)

  версия 20080912 DJ Bernstein Общественное достояние.

  **Форма вызова [`crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3883):**

  ```lm2
  crypto.libsodium\crypto_core_hsalsa20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_hsalsa20_ref2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=ru#line-17)

  Источник: [core_hsalsa20_ref2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=ru#line-1) · [crypto_core_hsalsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1a9a5444b7022c9a).

  <a id="reading-method-capi_1a9a5444b7022c9a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6834)

  **Форма вызова [`crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6834):**

  ```lm2
  crypto.libsodium\crypto_core_hsalsa20_constbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-19)

  Источник: [crypto_core_hsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_82855fe6662d504e).

  <a id="reading-method-capi_82855fe6662d504e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6839)

  **Форма вызова [`crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6839):**

  ```lm2
  crypto.libsodium\crypto_core_hsalsa20_inputbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-9)

  Источник: [crypto_core_hsalsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e4f35127a90479e).

  <a id="reading-method-capi_6e4f35127a90479e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6844)

  **Форма вызова [`crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6844):**

  ```lm2
  crypto.libsodium\crypto_core_hsalsa20_keybytes()
  ```

  **Реализация C:** [core_hsalsa20.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-14)

  Источник: [crypto_core_hsalsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6192808ca2fd20fe).

  <a id="reading-method-capi_6192808ca2fd20fe"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6849)

  **Форма вызова [`crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6849):**

  ```lm2
  crypto.libsodium\crypto_core_hsalsa20_outputbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-4)

  Источник: [crypto_core_hsalsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ae86fccd823f1a0).

  <a id="reading-method-capi_7ae86fccd823f1a0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3891)

  **Форма вызова [`crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L3891):**

  ```lm2
  crypto.libsodium\crypto_core_salsa20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-98)

  Источник: [crypto_core_salsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_18a9331a30457c7f).

  <a id="reading-method-capi_18a9331a30457c7f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L3900)

  LCOV_EXCL_START

  **Форма вызова [`crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L3900):**

  ```lm2
  crypto.libsodium\crypto_core_salsa2012(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-132)

  Источник: [core_salsa_ref.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-130) · [crypto_core_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d136b21fcc90c73).

  <a id="reading-method-capi_9d136b21fcc90c73"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6879)

  **Форма вызова [`crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6879):**

  ```lm2
  crypto.libsodium\crypto_core_salsa2012_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-158)

  Источник: [crypto_core_salsa2012.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb8cb04330182cfd).

  <a id="reading-method-capi_cb8cb04330182cfd"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6884)

  **Форма вызова [`crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6884):**

  ```lm2
  crypto.libsodium\crypto_core_salsa2012_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-146)

  Источник: [crypto_core_salsa2012.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5090b3a6f7afc523).

  <a id="reading-method-capi_5090b3a6f7afc523"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6889)

  **Форма вызова [`crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6889):**

  ```lm2
  crypto.libsodium\crypto_core_salsa2012_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-152)

  Источник: [crypto_core_salsa2012.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_321ccd37d9081077).

  <a id="reading-method-capi_321ccd37d9081077"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6894)

  **Форма вызова [`crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6894):**

  ```lm2
  crypto.libsodium\crypto_core_salsa2012_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-140)

  Источник: [crypto_core_salsa2012.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c1ea835dfeb86a2).

  <a id="reading-method-capi_5c1ea835dfeb86a2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L3908)

  **Форма вызова [`crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L3908):**

  ```lm2
  crypto.libsodium\crypto_core_salsa208(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-164)

  Источник: [crypto_core_salsa208.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0adbd05d22354684).

  <a id="reading-method-capi_0adbd05d22354684"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6899)

  **Форма вызова [`crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6899):**

  ```lm2
  crypto.libsodium\crypto_core_salsa208_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-190)

  Источник: [crypto_core_salsa208.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_857ea85f2da72f06).

  <a id="reading-method-capi_857ea85f2da72f06"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6904)

  **Форма вызова [`crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6904):**

  ```lm2
  crypto.libsodium\crypto_core_salsa208_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-178)

  Источник: [crypto_core_salsa208.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67710e5f31e5a5ab).

  <a id="reading-method-capi_67710e5f31e5a5ab"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6909)

  **Форма вызова [`crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6909):**

  ```lm2
  crypto.libsodium\crypto_core_salsa208_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-184)

  Источник: [crypto_core_salsa208.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-23) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6247f1886a2a8bc9).

  <a id="reading-method-capi_6247f1886a2a8bc9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6914)

  **Форма вызова [`crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6914):**

  ```lm2
  crypto.libsodium\crypto_core_salsa208_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-172)

  Источник: [crypto_core_salsa208.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e38b61f242bf06d).

  <a id="reading-method-capi_0e38b61f242bf06d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6919)

  **Форма вызова [`crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6919):**

  ```lm2
  crypto.libsodium\crypto_core_salsa20_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-124)

  Источник: [crypto_core_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0a3c0be5972a7087).

  <a id="reading-method-capi_0a3c0be5972a7087"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6924)

  **Форма вызова [`crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6924):**

  ```lm2
  crypto.libsodium\crypto_core_salsa20_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-112)

  Источник: [crypto_core_salsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4675867fa2bc66b5).

  <a id="reading-method-capi_4675867fa2bc66b5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6929)

  **Форма вызова [`crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6929):**

  ```lm2
  crypto.libsodium\crypto_core_salsa20_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-118)

  Источник: [crypto_core_salsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9f86283934f5dd5).

  <a id="reading-method-capi_b9f86283934f5dd5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6934)

  **Форма вызова [`crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6934):**

  ```lm2
  crypto.libsodium\crypto_core_salsa20_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-106)

  Источник: [crypto_core_salsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fd66b557a475f73f).

  <a id="reading-method-capi_fd66b557a475f73f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L5678)

  **Форма вызова [`crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L5678):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-53)

  Источник: [crypto_stream_salsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6c2e3e83075b992a).

  <a id="reading-method-capi_6c2e3e83075b992a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L5689)

  версия 20140420 DJ Bernstein Общественное достояние.

  **Форма вызова [`crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L5689):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa2012_ref.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-14)

  Источник: [stream_salsa2012_ref.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-1) · [crypto_stream_salsa2012.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_72b7f4ea5564347c).

  <a id="reading-method-capi_72b7f4ea5564347c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7924)

  **Форма вызова [`crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7924):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012_keybytes()
  ```

  **Реализация C:** [stream_salsa2012.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-5)

  Источник: [crypto_stream_salsa2012.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-24) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e9ce3af841caef74).

  <a id="reading-method-capi_e9ce3af841caef74"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8645)

  **Форма вызова [`crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8645):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa2012.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-23)

  Источник: [crypto_stream_salsa2012.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:8640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8640) · [stream_salsa2012.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b261ded5f138e606).

  <a id="reading-method-capi_b261ded5f138e606"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7929)

  **Форма вызова [`crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7929):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa2012.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-17)

  Источник: [crypto_stream_salsa2012.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e12a0172e22f536).

  <a id="reading-method-capi_8e12a0172e22f536"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7934)

  **Форма вызова [`crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7934):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012_noncebytes()
  ```

  **Реализация C:** [stream_salsa2012.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-11)

  Источник: [crypto_stream_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eecabb60d1829637).

  <a id="reading-method-capi_eecabb60d1829637"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4403)

  **Форма вызова [`crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4403):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa2012_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-59)

  Источник: [crypto_stream_salsa2012.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-40) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b157686558d233bc).

  <a id="reading-method-capi_b157686558d233bc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L5700)

  LCOV_EXCL_START

  **Форма вызова [`crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L5700):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa208_ref.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-16)

  Источник: [stream_salsa208_ref.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-13) · [crypto_stream_salsa208.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7906d9610e000348).

  <a id="reading-method-capi_7906d9610e000348"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7940)

  LCOV_EXCL_START

  **Форма вызова [`crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7940):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208_keybytes()
  ```

  <a id="worked-capi_47edd2f31d67d4c3"></a>
  **Пример на LMX · `crypto_stream_salsa208_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_salsa208_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_stream_salsa208_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [stream_salsa208.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-7)

  Источник: [stream_salsa208.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-4) · [crypto_stream_salsa208.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-24) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_47edd2f31d67d4c3).

  <a id="reading-method-capi_47edd2f31d67d4c3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8655)

  **Форма вызова [`crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8655):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa208.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-25)

  Источник: [crypto_stream_salsa208.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-49) · [LMX adapter: crypto.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8650) · [stream_salsa208.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4df8cba490295d0d).

  <a id="reading-method-capi_4df8cba490295d0d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7945)

  **Форма вызова [`crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7945):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa208.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-19)

  Источник: [crypto_stream_salsa208.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a155bdcc4d6a7146).

  <a id="reading-method-capi_a155bdcc4d6a7146"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7950)

  **Форма вызова [`crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7950):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208_noncebytes()
  ```

  **Реализация C:** [stream_salsa208.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-13)

  Источник: [crypto_stream_salsa208.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_92d2beb187843869).

  <a id="reading-method-capi_92d2beb187843869"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4414)

  **Форма вызова [`crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4414):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa208_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-61)

  Источник: [crypto_stream_salsa208.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_99a03131d0fc3b0d).

  <a id="reading-method-capi_99a03131d0fc3b0d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7955)

  **Форма вызова [`crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7955):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_keybytes()
  ```

  **Реализация C:** [stream_salsa20.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-35)

  Источник: [crypto_stream_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61814b008aef9b96).

  <a id="reading-method-capi_61814b008aef9b96"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8665)

  **Форма вызова [`crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8665):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa20.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-77)

  Источник: [crypto_stream_salsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:8660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8660) · [stream_salsa20.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fb35c69ad7695ce3).

  <a id="reading-method-capi_fb35c69ad7695ce3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7960)

  **Форма вызова [`crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7960):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa20.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-47)

  Источник: [crypto_stream_salsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98d478dfe647e7f0).

  <a id="reading-method-capi_98d478dfe647e7f0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7965)

  **Форма вызова [`crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7965):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_noncebytes()
  ```

  **Реализация C:** [stream_salsa20.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-41)

  Источник: [crypto_stream_salsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bc12eb32e1860a7).

  <a id="reading-method-capi_4bc12eb32e1860a7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4425)

  **Форма вызова [`crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4425):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-69)

  Источник: [crypto_stream_salsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a258c60c035ea761).

  <a id="reading-method-capi_a258c60c035ea761"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4634)

  **Форма вызова [`crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4634):**

  ```lm2
  crypto.libsodium\crypto_stream_salsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-60)

  Источник: [crypto_stream_salsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4605) · [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aaf1bc3caad986ce).

  <a id="reading-method-capi_aaf1bc3caad986ce"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L5720)

  **Форма вызова [`crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L5720):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-8)

  Источник: [crypto_stream_xsalsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f66d96d5d562ffe9).

  <a id="reading-method-capi_f66d96d5d562ffe9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985)

  **Форма вызова [`crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_keybytes()
  ```

  **Реализация C:** [stream_xsalsa20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-45)

  Источник: [crypto_stream_xsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e7e30a3b856fe0ed).

  <a id="reading-method-capi_e7e30a3b856fe0ed"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8685)

  **Форма вызова [`crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8685):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_keygen(input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-63)

  Источник: [crypto_stream_xsalsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8680) · [stream_xsalsa20.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_847fef1b6787e704).

  <a id="reading-method-capi_847fef1b6787e704"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7990)

  **Форма вызова [`crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7990):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_messagebytes_max()
  ```

  **Реализация C:** [stream_xsalsa20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-57)

  Источник: [crypto_stream_xsalsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e2c8a55e1e4e2557).

  <a id="reading-method-capi_e2c8a55e1e4e2557"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7995)

  **Форма вызова [`crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7995):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_noncebytes()
  ```

  **Реализация C:** [stream_xsalsa20.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-51)

  Источник: [crypto_stream_xsalsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d9a5557eb144c791).

  <a id="reading-method-capi_d9a5557eb144c791"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4456)

  **Форма вызова [`crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4456):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-37)

  Источник: [crypto_stream_xsalsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4a347cd530edef59).

  <a id="reading-method-capi_4a347cd530edef59"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4658)

  **Форма вызова [`crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4658):**

  ```lm2
  crypto.libsodium\crypto_stream_xsalsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-22)

  Источник: [crypto_stream_xsalsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4605) · [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0dbc69dc8e510604).

  <a id="reading-method-capi_0dbc69dc8e510604"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `out` | `in` содержит исходное двоичное представление IP-адреса или шифротекст; `out` получает преобразованное представление. Направление выбирается encrypt/decrypt. |
| `k`, `t` | `k` — ключ выбранного варианта IPcrypt; ND/NDX encrypt дополнительно получает tweak `t`. Размеры key/input/output/tweak берутся у соответствующих size-функций. |

- [`crypto.crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7064)

  **Форма вызова [`crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7064):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_bytes()
  ```

  <a id="worked-capi_b591a47b11475341"></a>
  **Пример на LMX · `crypto_ipcrypt_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_ipcrypt_bytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_ipcrypt_bytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_ipcrypt.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-24)

  Источник: [crypto_ipcrypt.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b591a47b11475341).

  <a id="reading-method-capi_b591a47b11475341"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5865)

  **Форма вызова [`crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5865):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-128)

  Источник: [crypto_ipcrypt.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:5857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5857)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_180b17e032fbbb4d).

  <a id="reading-method-capi_180b17e032fbbb4d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5873)

  **Форма вызова [`crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5873):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_encrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-120)

  Источник: [crypto_ipcrypt.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-79) · [LMX adapter: crypto.lm2:5857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5857)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7725907f9c1986f2).

  <a id="reading-method-capi_7725907f9c1986f2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7069)

  **Форма вызова [`crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7069):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-30)

  Источник: [crypto_ipcrypt.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b3397bcf2995b478).

  <a id="reading-method-capi_b3397bcf2995b478"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8490)

  **Форма вызова [`crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8490):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-96)

  Источник: [crypto_ipcrypt.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-64) · [LMX adapter: crypto.lm2:8486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9dbeffaef6d6af8e).

  <a id="reading-method-capi_9dbeffaef6d6af8e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5917)

  **Форма вызова [`crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5917):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-145)

  Источник: [crypto_ipcrypt.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-98) · [LMX adapter: crypto.lm2:5908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_908093c40f7c9ee1).

  <a id="reading-method-capi_908093c40f7c9ee1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5933)

  **Форма вызова [`crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5933):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_encrypt(input_out input_in input_t input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-136)

  Источник: [crypto_ipcrypt.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-91) · [LMX adapter: crypto.lm2:5922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_79ae2369ce33cd86).

  <a id="reading-method-capi_79ae2369ce33cd86"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7074)

  **Форма вызова [`crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7074):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_inputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-48)

  Источник: [crypto_ipcrypt.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b6cf59d14627927).

  <a id="reading-method-capi_7b6cf59d14627927"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7079)

  **Форма вызова [`crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7079):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-36)

  Источник: [crypto_ipcrypt.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48090b2117914d19).

  <a id="reading-method-capi_48090b2117914d19"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8508)

  **Форма вызова [`crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8508):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-102)

  Источник: [crypto_ipcrypt.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-67) · [LMX adapter: crypto.lm2:8504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8cbc26f3cf5851d).

  <a id="reading-method-capi_f8cbc26f3cf5851d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7084)

  **Форма вызова [`crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7084):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_outputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-54)

  Источник: [crypto_ipcrypt.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d306f5ff7a064a4c).

  <a id="reading-method-capi_d306f5ff7a064a4c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7089)

  **Форма вызова [`crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7089):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_nd_tweakbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-42)

  Источник: [crypto_ipcrypt.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1056380849142d95).

  <a id="reading-method-capi_1056380849142d95"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5887)

  **Форма вызова [`crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5887):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-162)

  Источник: [crypto_ipcrypt.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-111) · [LMX adapter: crypto.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c078d34cbb36e4b).

  <a id="reading-method-capi_5c078d34cbb36e4b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5903)

  **Форма вызова [`crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5903):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_encrypt(input_out input_in input_t input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-153)

  Источник: [crypto_ipcrypt.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-104) · [LMX adapter: crypto.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5848ac0a9e01802c).

  <a id="reading-method-capi_5848ac0a9e01802c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7094)

  **Форма вызова [`crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7094):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_inputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-72)

  Источник: [crypto_ipcrypt.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-49) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_531e3c5e9099bd8b).

  <a id="reading-method-capi_531e3c5e9099bd8b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7099)

  **Форма вызова [`crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7099):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-60)

  Источник: [crypto_ipcrypt.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a306db5f91d4c64b).

  <a id="reading-method-capi_a306db5f91d4c64b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8499)

  **Форма вызова [`crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8499):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-108)

  Источник: [crypto_ipcrypt.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-71) · [LMX adapter: crypto.lm2:8495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7816aec9fbf3eee4).

  <a id="reading-method-capi_7816aec9fbf3eee4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7104)

  **Форма вызова [`crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7104):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_outputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-78)

  Источник: [crypto_ipcrypt.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-53) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a77f84785069214a).

  <a id="reading-method-capi_a77f84785069214a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7109)

  **Форма вызова [`crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7109):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_ndx_tweakbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-66)

  Источник: [crypto_ipcrypt.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-45) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eff7ca2132b0c1fd).

  <a id="reading-method-capi_eff7ca2132b0c1fd"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7114)

  **Форма вызова [`crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7114):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_pfx_bytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-90)

  Источник: [crypto_ipcrypt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-61) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ffb179dc66f4a731).

  <a id="reading-method-capi_ffb179dc66f4a731"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5947)

  **Форма вызова [`crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5947):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_pfx_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-178)

  Источник: [crypto_ipcrypt.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2858feb66334b31d).

  <a id="reading-method-capi_2858feb66334b31d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5956)

  **Форма вызова [`crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5956):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_pfx_encrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-170)

  Источник: [crypto_ipcrypt.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-117) · [LMX adapter: crypto.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_836944de67556f55).

  <a id="reading-method-capi_836944de67556f55"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7119)

  **Форма вызова [`crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7119):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_pfx_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-84)

  Источник: [crypto_ipcrypt.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b78a2e4bbc6334bb).

  <a id="reading-method-capi_b78a2e4bbc6334bb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8517)

  **Форма вызова [`crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8517):**

  ```lm2
  crypto.libsodium\crypto_ipcrypt_pfx_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-114)

  Источник: [crypto_ipcrypt.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-75) · [LMX adapter: crypto.lm2:8513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8513)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e8b665ff16308ba6).

  <a id="reading-method-capi_e8b665ff16308ba6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n` | Ключ и nonce выбранного libsodium stream primitive; размеры возвращают keybytes и noncebytes. |
| `c`, `clen`, `m`, `mlen` | `crypto_stream` записывает `clen` байтов ключевого потока в `c`; `crypto_stream_xor` читает `m` и записывает `mlen` преобразованных байтов в `c`. |

- [`crypto.crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L5647)

  **Форма вызова [`crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L5647):**

  ```lm2
  crypto.libsodium\crypto_stream(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-30)

  Источник: [crypto_stream.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5637) · [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e96bfbf04d6e3d84).

  <a id="reading-method-capi_e96bfbf04d6e3d84"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7909)

  **Форма вызова [`crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7909):**

  ```lm2
  crypto.libsodium\crypto_stream_keybytes()
  ```

  <a id="worked-capi_f293857cdcc5cce1"></a>
  **Пример на LMX · `crypto_stream_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_stream_keybytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_stream.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-6)

  Источник: [crypto_stream.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f293857cdcc5cce1).

  <a id="reading-method-capi_f293857cdcc5cce1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8615)

  **Форма вызова [`crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8615):**

  ```lm2
  crypto.libsodium\crypto_stream_keygen(input_k)
  ```

  **Реализация C:** [crypto_stream.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-46)

  Источник: [crypto_stream.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:8610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8610) · [crypto_stream.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56570987913717a4).

  <a id="reading-method-capi_56570987913717a4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7914)

  **Форма вызова [`crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7914):**

  ```lm2
  crypto.libsodium\crypto_stream_messagebytes_max()
  ```

  **Реализация C:** [crypto_stream.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-18)

  Источник: [crypto_stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d05b46461c71c201).

  <a id="reading-method-capi_d05b46461c71c201"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7919)

  **Форма вызова [`crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7919):**

  ```lm2
  crypto.libsodium\crypto_stream_noncebytes()
  ```

  **Реализация C:** [crypto_stream.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-12)

  Источник: [crypto_stream.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03fe4c3df302fa53).

  <a id="reading-method-capi_03fe4c3df302fa53"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6392)

  **Форма вызова [`crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6392):**

  ```lm2
  crypto.libsodium\crypto_stream_primitive()
  ```

  **Реализация C:** [crypto_stream.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-24)

  Источник: [crypto_stream.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_758f32917bb28931).

  <a id="reading-method-capi_758f32917bb28931"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4445)

  **Форма вызова [`crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4445):**

  ```lm2
  crypto.libsodium\crypto_stream_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-38)

  Источник: [crypto_stream.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a6d2bf04cf9b6cf2).

  <a id="reading-method-capi_a6d2bf04cf9b6cf2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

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

- [`crypto.mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L13635)

  Эта function выполняет операцию AES-CBC шифрования или дешифрования полных блоков.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L13635):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование/дешифрование), над buffer входных данных, определенным в parameter `input`.

  Его можно вызывать столько раз, сколько необходимо, пока не будут обработаны все входные данные. mbedtls_aes_init(), и mbedtls_aes_setkey_enc() или mbedtls_aes_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  AES-CBC буферное шифрование/дешифрование

  Примечание. Эта function работает с полными блоками, то есть размер входных данных должен быть кратен размеру блока AES, равному `16` byte.

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  Если вам нужно сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [aes.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1072)

  Источник: [aes.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1069) · [aes.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-253) · [LMX adapter: crypto.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_82f7693205ec1a29).

  <a id="reading-method-capi_82f7693205ec1a29"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L13609)

  Эта function выполняет операцию шифрования или дешифрования AES-CFB128 .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L13609):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование или дешифрование), в buffer входных данных, определенном в parameter `input`.

  Для CFB необходимо настроить context с помощью mbedtls_aes_setkey_enc() независимо от того, выполняете ли вы операцию шифрования или дешифрования, то есть независимо от parameter `mode`. Это связано с тем, что режим CFB использует одно и то же расписание ключей для шифрования и дешифрования.

  AES-CFB128 буферное шифрование/дешифрование

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  Если вам необходимо сохранить содержимое IV, вам необходимо либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [aes.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1292)

  Источник: [aes.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1289) · [aes.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-349) · [LMX adapter: crypto.lm2:13587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2cea451c30b00df4).

  <a id="reading-method-capi_2cea451c30b00df4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L13650)

  Эта function выполняет операцию шифрования или дешифрования AES-CFB8 .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L13650):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_cfb8(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование/дешифрование), над buffer входных данных, определенным в parameter `input`.

  Из-за особенностей CFB вы должны использовать одно и то же расписание ключей как для операций шифрования, так и для дешифрования. Таким образом, вы должны использовать context, инициализированный с помощью mbedtls_aes_setkey_enc(), как для #MBEDTLS_AES_ENCRYPT, так и для #MBEDTLS_AES_DECRYPT.

  AES-CFB8 буферного шифрования/дешифрования.

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  Если вам нужно сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [aes.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1354)

  Источник: [aes.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1351) · [aes.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-397) · [LMX adapter: crypto.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e769ee4d89ffbb02).

  <a id="reading-method-capi_e769ee4d89ffbb02"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L13678)

  Эта function выполняет операцию шифрования или дешифрования AES-CTR .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L13678):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей CTR вы должны использовать одно и то же расписание ключей как для операций шифрования, так и для дешифрования. Таким образом, вы должны использовать context, инициализированный с помощью mbedtls_aes_setkey_enc(), как для #MBEDTLS_AES_ENCRYPT, так и для #MBEDTLS_AES_DECRYPT.

  AES-CTR шифрования/дешифрования buffer.

  предупреждение: никогда нельзя повторно использовать значение nonce с одним и тем же ключом. Это приведет к шифрованию void для двух сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  Существует две распространенные стратегии управления одноразовыми номерами с помощью CTR:

  1. . Вы можете обрабатывать все как одно сообщение, обрабатываемое последовательными вызовами этой function. В этом случае вы хотите установить для `nonce_counter` и `nc_off` значение 0 для первого вызова, а затем сохранить значения `nonce_counter`, `nc_off`  и \p stream_block при вызовах этой function, поскольку они будут обновляться этой function.

  Используя эту стратегию, вы не должны шифровать более 2**128
   блоков данных одним и тем же ключом.

  2. Вы можете зашифровать отдельные сообщения, разделив buffer \p nonce_counter на две области: первая используется для одноразового номера каждого сообщения и обрабатывается вами, а вторая обновляется этой function внутри.

  Например, вы можете зарезервировать первые byte 12 для одноразового номера каждого сообщения, а последние byte 4 для внутреннего использования. В этом случае, прежде чем вызывать эту function для нового сообщения, вам необходимо установить для первых byte 12 `nonce_counter` выбранное вами значение nonce, для последнего 4 — 0, а для `nc_off` — 0 (что приведет к \p stream_block игнорировать). Таким образом, вы можете зашифровать не более 2**96 -сообщений, содержащих до 2**32 -блоков, каждый с одним и тем же ключом.

  Одноразовый номер сообщения (или информация, достаточная для его восстановления) должен передаваться вместе с зашифрованным текстом и должен быть уникальным.
  Рекомендуемый способ обеспечить уникальность — использовать счетчик сообщений. Альтернативой является генерация случайных одноразовых номеров, но это ограничивает количество сообщений, которые можно надежно зашифровать:
  например, при использовании случайных одноразовых номеров 96 не следует шифровать более 2**32  сообщений одним и тем же ключом.

  Обратите внимание, что для обеих стратегий размеры измеряются в блоках и
  что блок AES представляет собой 16 byte.

  предупреждение: по возвращении `stream_block` содержит конфиденциальные данные. Его содержимое не должно быть записано в небезопасное storage и должно быть безопасно удалено, как только оно больше не понадобится.

  </details>

  **Реализация C:** [aes.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1437)

  Источник: [aes.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1434) · [aes.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-499) · [LMX adapter: crypto.lm2:13655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_461e675f1a073c66).

  <a id="reading-method-capi_461e675f1a073c66"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L13582)

  Эта function выполняет операцию одноблочного шифрования или дешифрования AES.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L13582):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование или дешифрование), в buffer входных данных, определенном в parameter `input`.

  mbedtls_aes_init(), и mbedtls_aes_setkey_enc() или mbedtls_aes_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  AES-ECB блочное шифрование/дешифрование

  </details>

  **Реализация C:** [aes.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1024)

  Источник: [aes.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1021) · [aes.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-223) · [LMX adapter: crypto.lm2:13566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cafd740030aaebb8).

  <a id="reading-method-capi_cafd740030aaebb8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L13703)

  Эта function выполняет операцию шифрования или дешифрования (AES-OFB (Output Feedback Mode).

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L13703):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_ofb(input_ctx input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для OFB вы должны настроить context с помощью mbedtls_aes_setkey_enc(), независимо от того, выполняете ли вы операцию шифрования или дешифрования. Это связано с тем, что режим OFB использует одно и то же расписание ключей для шифрования и дешифрования.

  Операция OFB идентична для шифрования и дешифрования, поэтому указывать режим работы не требуется.

  AES-OFB (Output Feedback Mode) шифрование/дешифрование buffer

  Примечание. При выходе содержимое iv, вектора инициализации, обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming" путем инициализации iv_off до 0 перед первым вызовом и сохранения его значения между вызовами.

  Для использования без потоковой передачи iv должен инициализироваться при каждом вызове с уникальным значением, а для iv_off при каждом вызове должно быть установлено значение 0.

  Если вам необходимо сохранить содержимое вектора инициализации, вы должны либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  предупреждение: для режима OFB вектор инициализации должен быть уникальным для каждой операции шифрования. Повторное использование вектора инициализации поставит под угрозу безопасность.

  </details>

  **Реализация C:** [aes.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1398)

  Источник: [aes.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1395) · [aes.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-443) · [LMX adapter: crypto.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_271050a513a0e30f).

  <a id="reading-method-capi_271050a513a0e30f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L13761)

  Эта function выполняет операцию шифрования или дешифрования AES-XTS  для всего блока данных XTS.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH, если размер `length` меньше блока AES (16 byte) или если длина \p больше блоков 2^20 (16 MiB).

  **Форма вызова [`mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L13761):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_crypt_xts(input_ctx input_mode input_length input_data_unit input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AES-XTS Шифрование или расшифровка блоков в зависимости от их местоположения, определенного номером блока данных. Номер блока данных должен быть указан с помощью `data_unit.`

  NIST SP 800-38E. Максимальный размер блока данных ограничивается блоками 2^20
  AES . Если блок данных больше этого, эта function возвращает #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH.

  AES-XTS buffer шифрование/дешифрование.

  Использование MBEDTLS_OPTIMIZE_FOR_PERFORMANCE здесь и для mbedtls_gf128mul_x_ble() — это трехкратное улучшение производительности для gcc -Os, если у нас есть аппаратная поддержка AES.

  </details>

  **Реализация C:** [aes.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1189)

  Источник: [aes.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1180) · [aes.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-304) · [LMX adapter: crypto.lm2:13737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc5f330f87ccbc3b).

  <a id="reading-method-capi_cc5f330f87ccbc3b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L21711)

  Эта function освобождает и очищает указанный context AES.

  **Форма вызова [`mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L21711):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_free(input_ctx)
  ```

  **Реализация C:** [aes.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-497)

  Источник: [aes.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-109) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705) · [aes.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-116) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bea167a923487409).

  <a id="reading-method-capi_bea167a923487409"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L21717)

  Эта function инициализирует указанный context AES.

  **Форма вызова [`mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L21717):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  </details>

  **Реализация C:** [aes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-492)

  Источник: [aes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-99) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705) · [aes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-107) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd78d54a4f68c9a5).

  <a id="reading-method-capi_bd78d54a4f68c9a5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242)

  Процедура проверки.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_self_test(input_verbose)
  ```

  <a id="worked-capi_6355911b98313bfc"></a>
  **Пример на LMX · `mbedtls_aes_self_test`**

  Проверим `AES` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_aes_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [aes.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1817)

  Источник: [aes.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1814) · [aes.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-616) · [LMX adapter: crypto.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6355911b98313bfc).

  <a id="reading-method-capi_6355911b98313bfc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13551)

  Эта function устанавливает ключ дешифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13551):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расписание ключей AES (расшифровка)

  </details>

  **Реализация C:** [aes.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-687)

  Источник: [aes.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-683) · [aes.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-159) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16c43cf0c1d82088).

  <a id="reading-method-capi_16c43cf0c1d82088"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13561)

  Эта function устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13561):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расписание ключей AES (шифрование)

  </details>

  **Реализация C:** [aes.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-576)

  Источник: [aes.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-572) · [aes.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-139) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_98dcfbc9bcd87a88).

  <a id="reading-method-capi_98dcfbc9bcd87a88"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L21728)

  Эта function освобождает и очищает указанный context AES XTS .

  **Форма вызова [`mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L21728):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_xts_free(input_ctx)
  ```

  **Реализация C:** [aes.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-513)

  Источник: [aes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-129) · [LMX adapter: crypto.lm2:21722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21722) · [aes.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-136) · [LMX adapter: crypto.lm2:21722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4f991aaaa405d50f).

  <a id="reading-method-capi_4f991aaaa405d50f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L21734)

  Эта function инициализирует указанный context AES XTS .

  **Форма вызова [`mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L21734):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_xts_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  </details>

  **Реализация C:** [aes.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-507)

  Источник: [aes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-119) · [LMX adapter: crypto.lm2:21722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21722) · [aes.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-127) · [LMX adapter: crypto.lm2:21722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93bd3240f9f178a5).

  <a id="reading-method-capi_93bd3240f9f178a5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13721)

  Эта function подготавливает context XTS для расшифровки и устанавливает ключ расшифровки.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13721):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_xts_setkey_dec(input_ctx input_key input_keybits)
  ```

  **Реализация C:** [aes.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-806)

  Источник: [aes.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-201) · [LMX adapter: crypto.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13708) · [aes.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-218) · [LMX adapter: crypto.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91b5a9f93a16c56f).

  <a id="reading-method-capi_91b5a9f93a16c56f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13732)

  Эта function подготавливает context XTS для шифрования и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13732):**

  ```lm2
  crypto.mbedtls\mbedtls_aes_xts_setkey_enc(input_ctx input_key input_keybits)
  ```

  **Реализация C:** [aes.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-782)

  Источник: [aes.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-180) · [LMX adapter: crypto.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13708) · [aes.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-197) · [LMX adapter: crypto.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_63b4be51f715be50).

  <a id="reading-method-capi_63b4be51f715be50"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13524)

  Внутренняя function расшифровки блока AES. Это доступно только для того, чтобы можно было переопределить его, используя MBEDTLS_AES_DECRYPT_ALT.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13524):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_aes_decrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AES-ECB расшифровка блока

  </details>

  **Реализация C:** [aes.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-945)

  Источник: [aes.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-941) · [aes.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-598) · [LMX adapter: crypto.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_439eb0c478ea8d86).

  <a id="reading-method-capi_439eb0c478ea8d86"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13534)

  Внутренняя function блочного шифрования AES. Это доступно только для возможности переопределить его с помощью MBEDTLS_AES_ENCRYPT_ALT.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13534):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_aes_encrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AES-ECB блочное шифрование

  </details>

  **Реализация C:** [aes.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-883)

  Источник: [aes.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-879) · [aes.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-581) · [LMX adapter: crypto.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2230c161b42b3d79).

  <a id="reading-method-capi_2230c161b42b3d79"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6244)

  **Форма вызова [`sodium_runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6244):**

  ```lm2
  crypto.libsodium\runtime_has_aesni()
  ```

  **Реализация C:** [runtime.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-391)

  Источник: [runtime.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d3989f537c8a1c9a).

  <a id="reading-method-capi_d3989f537c8a1c9a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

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

- [`crypto.mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L13861)

  Эта function выполняет операцию ARIA-CBC шифрования или дешифрования полных блоков.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L13861):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование/дешифрование), над buffer входных данных, определенным в parameter `input`.

  Его можно вызывать столько раз, сколько необходимо, пока не будут обработаны все входные данные. mbedtls_aria_init(), и mbedtls_aria_setkey_enc() или mbedtls_aria_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  ARIA-CBC буферное шифрование/дешифрование

  Примечание. Эта function работает с выровненными блоками, то есть входной размер должен быть кратен размеру блока ARIA, равному 16 byte.

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  Если вам нужно сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [aria.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-512)

  Источник: [aria.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-509) · [aria.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-147) · [LMX adapter: crypto.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6b01b7bf9726a40e).

  <a id="reading-method-capi_6b01b7bf9726a40e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L13834)

  Эта function выполняет операцию шифрования или дешифрования ARIA-CFB128 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L13834):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование или дешифрование), в buffer входных данных, определенном в parameter `input`.

  Для CFB необходимо настроить context с помощью mbedtls_aria_setkey_enc() независимо от того, выполняете ли вы операцию шифрования или дешифрования, то есть независимо от parameter `mode`. Это связано с тем, что режим CFB использует одно и то же расписание ключей для шифрования и дешифрования.

  ARIA-CFB128 буферное шифрование/дешифрование

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  Если вам необходимо сохранить содержимое IV, вам необходимо либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [aria.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-563)

  Источник: [aria.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-560) · [aria.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-197) · [LMX adapter: crypto.lm2:13810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13810)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9e5688e2f9083a9c).

  <a id="reading-method-capi_9e5688e2f9083a9c"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L13890)

  Эта function выполняет операцию шифрования или дешифрования ARIA-CTR .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L13890):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей CTR вы должны использовать одно и то же расписание ключей как для операций шифрования, так и для дешифрования. Таким образом, вы должны использовать context, инициализированный с помощью mbedtls_aria_setkey_enc(), как для #MBEDTLS_ARIA_ENCRYPT, так и для #MBEDTLS_ARIA_DECRYPT.

  ARIA-CTR шифрования/дешифрования buffer.

  предупреждение: никогда нельзя повторно использовать значение nonce с одним и тем же ключом. Это приведет к шифрованию void для двух сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  Существует две распространенные стратегии управления одноразовыми номерами с помощью CTR:

  1. . Вы можете обрабатывать все как одно сообщение, обрабатываемое последовательными вызовами этой function. В этом случае вы хотите установить для `nonce_counter` и `nc_off` значение 0 для первого вызова, а затем сохранить значения `nonce_counter`, `nc_off`  и \p stream_block при вызовах этой function, поскольку они будут обновляться этой function.

  Используя эту стратегию, вы не должны шифровать более 2**128
   блоков данных одним и тем же ключом.

  2. Вы можете зашифровать отдельные сообщения, разделив buffer \p nonce_counter на две области: первая используется для одноразового номера каждого сообщения и обрабатывается вами, а вторая обновляется этой function внутри.

  Например, вы можете зарезервировать первые byte 12 для одноразового номера каждого сообщения, а последние byte 4 для внутреннего использования. В этом случае, прежде чем вызывать эту function для нового сообщения, вам необходимо установить для первых byte 12 `nonce_counter` выбранное вами значение nonce, для последнего 4 — 0, а для `nc_off` — 0 (что приведет к \p stream_block игнорировать). Таким образом, вы можете зашифровать не более 2**96 -сообщений, содержащих до 2**32 -блоков, каждый с одним и тем же ключом.

  Одноразовый номер сообщения (или информация, достаточная для его восстановления) должен передаваться вместе с зашифрованным текстом и должен быть уникальным.
  Рекомендуемый способ обеспечить уникальность — использовать счетчик сообщений. Альтернативой является генерация случайных одноразовых номеров, но это ограничивает количество сообщений, которые можно надежно зашифровать:
  например, при использовании случайных одноразовых номеров 96 не следует шифровать более 2**32  сообщений одним и тем же ключом.

  Обратите внимание, что для обеих стратегий размеры измеряются в блоках и
  что блок ARIA представляет собой 16 byte.

  предупреждение: по возвращении `stream_block` содержит конфиденциальные данные. Его содержимое не должно быть записано в небезопасное storage и должно быть безопасно удалено, как только оно больше не понадобится.

  </details>

  **Реализация C:** [aria.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-620)

  Источник: [aria.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-617) · [aria.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-248) · [LMX adapter: crypto.lm2:13866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3eb4d3122a8ba7ad).

  <a id="reading-method-capi_3eb4d3122a8ba7ad"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L13805)

  Эта function выполняет операцию одноблочного шифрования или дешифрования ARIA.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L13805):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет шифрование или дешифрование (в зависимости от того, был ли установлен ключ для шифрования при дешифровании) в buffer входных данных, определенном в parameter `input`.

  mbedtls_aria_init(), и mbedtls_aria_setkey_enc() или mbedtls_aria_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  Зашифровать блок

  </details>

  **Реализация C:** [aria.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-441)

  Источник: [aria.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-438) · [aria.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-122) · [LMX adapter: crypto.lm2:13793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13793)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b712ef48deda7271).

  <a id="reading-method-capi_b712ef48deda7271"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L21745)

  Эта function освобождает и очищает указанный context ARIA.

  **Форма вызова [`mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L21745):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Очистить context

  </details>

  **Реализация C:** [aria.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-499)

  Источник: [aria.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-498) · [aria.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:21739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bbd42e6898ed0924).

  <a id="reading-method-capi_bbd42e6898ed0924"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L21751)

  Эта function инициализирует указанный context ARIA.

  **Форма вызова [`mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L21751):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  Инициализировать context

  </details>

  **Реализация C:** [aria.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-493)

  Источник: [aria.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-492) · [aria.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:21739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8c0ec49dcc516ce2).

  <a id="reading-method-capi_8c0ec49dcc516ce2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10049)

  Процедура проверки.

  **Результат:** `0` в случае успеха или `1` в случае неудачи.

  **Форма вызова [`mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10049):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [aria.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-811)

  Источник: [aria.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-808) · [aria.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-331) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_427c6c5c832e5d24).

  <a id="reading-method-capi_427c6c5c832e5d24"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13778)

  Эта function устанавливает ключ дешифрования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13778):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить ключ дешифрования

  </details>

  **Реализация C:** [aria.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-409)

  Источник: [aria.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-405) · [aria.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-102) · [LMX adapter: crypto.lm2:13766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f8ee665a1475546d).

  <a id="reading-method-capi_f8ee665a1475546d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13788)

  Эта function устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13788):**

  ```lm2
  crypto.mbedtls\mbedtls_aria_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить cryptographic key

  </details>

  **Реализация C:** [aria.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-347)

  Источник: [aria.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-344) · [aria.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-82) · [LMX adapter: crypto.lm2:13766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_af1c36bc1c3748bf).

  <a id="reading-method-capi_af1c36bc1c3748bf"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21173)

  Эта function возвращает ненулевое значение, если размер IV для данного шифра является переменным.

  **Результат:** Ненулевое значение, если размер IV является переменным, и `0` в противном случае.
  `0`, если данный pointer равен `NULL.`.

  **Форма вызова [`mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21173):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_has_variable_iv_size(input_info)
  ```

  <a id="worked-capi_e628d2c2d29ecf36"></a>
  **Пример на LMX · `mbedtls_cipher_info_has_variable_iv_size`**

  Сверим ответ `mbedtls_cipher_info_has_variable_iv_size` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto.mbedtls\mbedtls_cipher_info_has_variable_iv_size(info)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-583) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166)

  Источник: [cipher.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-574) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166) · [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-583) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e628d2c2d29ecf36).

  <a id="reading-method-capi_e628d2c2d29ecf36"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21180)

  Эта function возвращает ненулевое значение, если длина ключа для данного шифра является переменной.

  **Результат:** Ненулевое значение, если длина ключа переменная, в противном случае `0`.
  `0`, если данный pointer равен `NULL.`.

  **Форма вызова [`mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21180):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_has_variable_key_bitlen(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-564) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166)

  Источник: [cipher.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-555) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166) · [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-564) · [LMX adapter: crypto.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c23322176225eb9e).

  <a id="reading-method-capi_c23322176225eb9e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст Camellia подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L14070)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CBC .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L14070):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-CBC буферное шифрование/дешифрование

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [camellia.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-519)

  Источник: [camellia.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-516) · [camellia.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:14050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c299aef477e9f6dd).

  <a id="reading-method-capi_c299aef477e9f6dd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L14045)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CFB128 .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L14045):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-CFB128 буферное шифрование/дешифрование

  Примечание. Из-за особенностей режима CFB вам следует использовать один и тот же ключ как для шифрования, так и для дешифрования. В частности, вызовам этой function должно предшествовать расписание ключей через mbedtls_camellia_setkey_enc() независимо от того, является ли `mode` #MBEDTLS_CAMELLIA_ENCRYPT или #MBEDTLS_CAMELLIA_DECRYPT.

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [camellia.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-569)

  Источник: [camellia.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-566) · [camellia.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-160) · [LMX adapter: crypto.lm2:14022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2c9cd82bd5d275f2).

  <a id="reading-method-capi_2c9cd82bd5d275f2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L14096)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CTR .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L14096):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  *Примечание Из-за особенностей режима CTR вам следует использовать один и тот же ключ как для шифрования, так и для дешифрования. В частности, вызовам этой function должно предшествовать ключевое расписание через mbedtls_camellia_setkey_enc() независимо от того, является ли режим #MBEDTLS_CAMELLIA_ENCRYPT или #MBEDTLS_CAMELLIA_DECRYPT.

  Camellia-CTR буферное шифрование/дешифрование

  предупреждение: никогда нельзя повторно использовать значение nonce с одним и тем же ключом. Это приведет к шифрованию void для двух сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  Существует две распространенные стратегии управления одноразовыми номерами с помощью CTR:

  1. . Вы можете обрабатывать все как одно сообщение, обрабатываемое последовательными вызовами этой function. В этом случае вы хотите установить для `nonce_counter` и `nc_off` значение 0 для первого вызова, а затем сохранить значения `nonce_counter`, `nc_off`  и \p stream_block при вызовах этой function, поскольку они будут обновляться этой function.

  Используя эту стратегию, вы не должны шифровать более 2**128
   блоков данных одним и тем же ключом.

  2. Вы можете зашифровать отдельные сообщения, разделив buffer \p nonce_counter на две области: первая используется для одноразового номера каждого сообщения и обрабатывается вами, а вторая обновляется этой function внутри.

  Например, вы можете зарезервировать первые byte `12` для одноразового номера каждого сообщения, а последние byte `4` для внутреннего использования.
  В этом случае перед вызовом этой function для нового сообщения вам необходимо установить для первых `12` byte `nonce_counter` выбранное вами значение nonce, для последних четырех - `0`, а для `nc_off` - `0` (что приведет к игнорированию `stream_block`). Таким образом, вы можете зашифровать максимум сообщений `2**96`, содержащих до блоков `2**32`, каждое с одним и тем же ключом.

  Nonce для каждого сообщения (или информация, достаточная для его восстановления) должен передаваться вместе с зашифрованным текстом и должен быть уникальным. Рекомендуемый способ обеспечить уникальность — использовать счетчик сообщений. Альтернативой является генерация случайных одноразовых номеров, но это ограничивает количество сообщений, которые могут быть безопасно переданы.
  зашифровано: например, с помощью случайных одноразовых номеров 96-bit не следует шифровать более 2**32  сообщений одним и тем же ключом.

  Обратите внимание, что для обеих стратегий размеры измеряются в блоках и
  что блок CAMELLIA представляет собой `16` byte.

  предупреждение: по возвращении `stream_block` содержит конфиденциальные данные. Его содержимое не должно быть записано в небезопасное storage и должно быть безопасно удалено, как только оно больше не понадобится.

  </details>

  **Реализация C:** [camellia.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-622)

  Источник: [camellia.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-619) · [camellia.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-207) · [LMX adapter: crypto.lm2:14075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ae42bb16e1d543e).

  <a id="reading-method-capi_8ae42bb16e1d543e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L14017)

  Выполните операцию шифрования/дешифрования блока CAMELLIA-ECB .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L14017):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-ECB блочное шифрование/дешифрование

  </details>

  **Реализация C:** [camellia.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-453)

  Источник: [camellia.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-450) · [camellia.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-102) · [LMX adapter: crypto.lm2:14004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd9a7eed8a22efbb).

  <a id="reading-method-capi_bd9a7eed8a22efbb"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L21795)

  Очистите context CAMELLIA.

  **Форма вызова [`mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L21795):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, его необходимо инициализировать.

  </details>

  **Реализация C:** [camellia.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-279)

  Источник: [camellia.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-59) · [LMX adapter: crypto.lm2:21789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21789) · [camellia.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:21789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0de4d686df882fe1).

  <a id="reading-method-capi_0de4d686df882fe1"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L21801)

  Инициализируйте context CAMELLIA.

  **Форма вызова [`mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L21801):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_init(input_ctx)
  ```

  **Реализация C:** [camellia.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-274)

  Источник: [camellia.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-51) · [LMX adapter: crypto.lm2:21789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21789) · [camellia.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:21789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19cbd650ea8e6be6).

  <a id="reading-method-capi_19cbd650ea8e6be6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10063)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10063):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_self_test(input_verbose)
  ```

  <a id="worked-capi_e27e9e53b0f35970"></a>
  **Пример на LMX · `mbedtls_camellia_self_test`**

  Проверим `CAMELLIA` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_camellia_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [camellia.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-862)

  Источник: [camellia.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-859) · [camellia.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-292) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e27e9e53b0f35970).

  <a id="reading-method-capi_e27e9e53b0f35970"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13990)

  Выполните операцию расписания ключей CAMELLIA для расшифровки.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L13990):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  192 или `256.`

  Расписание ключей Камелии (расшифровка)

  </details>

  **Реализация C:** [camellia.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-403)

  Источник: [camellia.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-399) · [camellia.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:13979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13979)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1d45527e9f0e1351).

  <a id="reading-method-capi_1d45527e9f0e1351"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13999)

  Выполните операцию расписания ключей CAMELLIA для шифрования.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L13999):**

  ```lm2
  crypto.mbedtls\mbedtls_camellia_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  192 или `256.`

  Расписание ключей Camellia (шифрование)

  </details>

  **Реализация C:** [camellia.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-291)

  Источник: [camellia.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-288) · [camellia.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-68) · [LMX adapter: crypto.lm2:13979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13979)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d26ca577c96e85bb).

  <a id="reading-method-capi_d26ca577c96e85bb"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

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

- [`crypto.mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14653)

  Эта function проверяет тег на наличие шифров AEAD. В настоящее время поддерживается GCM и ChaCha20+Poly1305. Его необходимо вызывать после mbedtls_cipher_finish() или mbedtls_cipher_finish_padded().

  **Результат:** `0` об успехе.
  Конкретный error code при сбое.

  **Форма вызова [`mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14653):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_check_tag(input_ctx input_tag input_tag_len)
  ```

  **Реализация C:** [cipher.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1254)

  Источник: [cipher.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1082) · [LMX adapter: crypto.lm2:14640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14640) · [cipher.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1096) · [LMX adapter: crypto.lm2:14640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c26a460c8e5182f0).

  <a id="reading-method-capi_c26a460c8e5182f0"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L14756)

  Общая универсальная function шифрования/дешифрования для всех шифров, кроме конструкций AEAD.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED при расшифровке ожидает полного блока, но не получает его.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING при неправильном заполнении при расшифровке.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L14756):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_crypt(input_ctx input_iv input_iv_len input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  Пакетно-ориентированная оболочка для режимов, отличных от AEAD.

  Примечание. Некоторые шифры не используют IV и nonce. Для этих шифров используйте `iv` = NULL  и `iv_len` = 0..

  </details>

  **Реализация C:** [cipher.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1335)

  Источник: [cipher.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1332) · [cipher.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1100) · [LMX adapter: crypto.lm2:14729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d68df717b8acc142).

  <a id="reading-method-capi_d68df717b8acc142"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14872)

  Общая function завершения шифрования. Если данные все еще необходимо удалить из неполного блока, содержащиеся в нем данные дополняются до размера последнего блока и записываются в buffer `output`.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED при расшифровке ожидает полного блока, но не получает его.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING при неправильном заполнении при расшифровке. Обратите внимание, что ошибки недопустимого заполнения следует обрабатывать осторожно; см. предупреждение выше.
  error code, зависящий от шифрования, в случае сбоя.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14872):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_finish(input_ctx input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function сообщает о недопустимом заполнении посредством error code. Злоумышленники смогут расшифровать зашифрованные данные, если они смогут отправить выбранные зашифрованные тексты и определить, имеет ли он допустимое заполнение или нет, либо посредством прямого наблюдения, либо через побочный канал, такой как синхронизация. Это известно как атака оракула заполнения.
  Поэтому приложения, вызывающие эту function для расшифровки с использованием шифра, включающего заполнение, должны позаботиться об обработке ошибок. Предпочтительно, чтобы такие приложения использовали mbedtls_cipher_finish_padded() вместо этой function.

  </details>

  **Реализация C:** [cipher.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1134)

  Источник: [cipher.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-970) · [LMX adapter: crypto.lm2:14854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14854) · [cipher.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1011) · [LMX adapter: crypto.lm2:14854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12f978ee0e7dce9c).

  <a id="reading-method-capi_12f978ee0e7dce9c"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L14896)

  Общая function завершения шифрования. Если данные все еще необходимо удалить из неполного блока, содержащиеся в нем данные дополняются до размера последнего блока и записываются в buffer `output`.

  **Результат:** `0` об успехе.
  Также `0` для расшифровки с неверным заполнением.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED при расшифровке ожидает полного блока, но не получает его.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L14896):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_finish_padded(input_ctx input_output input_olen input_invalid_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  *invalid_padding — это `0`, если зашифрованный текст был действительным, и все bit равны единице, если зашифрованный текст имел недопустимое дополнение.
  При шифровании или в режиме без заполнения (включая все режимы с аутентификацией) `*invalid_padding` в случае успеха становится `0`.
  Значение в `*invalid_padding` не указано, если эта function возвращает ненулевой статус.

  Примечание. Эта function аналогична mbedtls_cipher_finish().
  Единственное отличие состоит в том, что он сообщает о недопустимой расшифровке заполнения по-другому, через parameter `invalid_padding`, а не через error code.
  Для шифрования и в режимах без заполнения (включая все режимы с аутентификацией) эта function идентична mbedtls_cipher_finish().

  </details>

  **Реализация C:** [cipher.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1025)

  Источник: [cipher.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1014) · [LMX adapter: crypto.lm2:14877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14877) · [cipher.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1057) · [LMX adapter: crypto.lm2:14877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad00e3a4a288801b).

  <a id="reading-method-capi_ad00e3a4a288801b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L21883)

  Эта function освобождает и очищает специфичный для шифра context `ctx.`. За освобождение самого `ctx` остается ответственность вызывающей стороны.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L21883):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_free(input_ctx)
  ```

  **Реализация C:** [cipher.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-207)

  Источник: [cipher.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-600) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876) · [cipher.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-609) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5f4f7a6546379d0d).

  <a id="reading-method-capi_5f4f7a6546379d0d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L21149)

  Эта function возвращает размер блока данного шифра в byte.

  **Результат:** Размер блока базового шифра.
  `1`, если шифр является потоковым.
  `0`, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L21149):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_block_size(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-685) · [LMX adapter: crypto.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21141)

  Источник: [cipher.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-675) · [LMX adapter: crypto.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21141) · [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-685) · [LMX adapter: crypto.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_778debfdc02875d6).

  <a id="reading-method-capi_778debfdc02875d6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L21114)

  Эта function возвращает режим работы шифра. Например, MBEDTLS_MODE_CBC.

  **Результат:** Режим работы.
  #MBEDTLS_MODE_NONE, если `ctx` не был инициализирован.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L21114):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_cipher_mode(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-704) · [LMX adapter: crypto.lm2:21107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21107)

  Источник: [cipher.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-695) · [LMX adapter: crypto.lm2:21107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21107) · [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-704) · [LMX adapter: crypto.lm2:21107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_49bcac531bfceebd).

  <a id="reading-method-capi_49bcac531bfceebd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21096)

  Эта function возвращает размер IV или nonce шифра в byte.

  **Результат:** Рекомендуемый размер IV, если IV не установлен.
  `0` для шифров, не использующих IV или nonce.
  Фактический размер, если установлен IV.

  **Форма вызова [`mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21096):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_iv_size(input_ctx)
  ```

  <a id="worked-capi_3aa2417f793de706"></a>
  **Пример на LMX · `mbedtls_cipher_get_iv_size`**

  Сверим ответ `mbedtls_cipher_get_iv_size` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto.mbedtls\mbedtls_cipher_get_iv_size(ctx)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-724) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088)

  Источник: [cipher.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-714) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088) · [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-724) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3aa2417f793de706).

  <a id="reading-method-capi_3aa2417f793de706"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21103)

  Эта function возвращает длину ключа шифра.

  **Результат:** Длина ключа шифра в bit.
  #MBEDTLS_KEY_LENGTH_NONE, если `ctx` не был инициализирован.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21103):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_key_bitlen(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-785) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088)

  Источник: [cipher.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-776) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088) · [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-785) · [LMX adapter: crypto.lm2:21088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21088)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cdc0d9d0fb3c8982).

  <a id="reading-method-capi_cdc0d9d0fb3c8982"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21084)

  Эта function возвращает имя данного шифра в виде string.

  **Результат:** Название шифра.
  NULL, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21084):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_name(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-766) · [LMX adapter: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21077)

  Источник: [cipher.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-757) · [LMX adapter: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21077) · [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-766) · [LMX adapter: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4426f7d2807b17c2).

  <a id="reading-method-capi_4426f7d2807b17c2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L21137)

  Эта function возвращает работу данного шифра.

  **Результат:** type операции: #MBEDTLS_ENCRYPT или #MBEDTLS_DECRYPT.
  #MBEDTLS_OPERATION_NONE, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L21137):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_operation(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-804) · [LMX adapter: crypto.lm2:21129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21129)

  Источник: [cipher.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-796) · [LMX adapter: crypto.lm2:21129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21129) · [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-804) · [LMX adapter: crypto.lm2:21129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e6a007ed0a52479).

  <a id="reading-method-capi_3e6a007ed0a52479"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21125)

  Эта function возвращает type данного шифра.

  **Результат:** type шифра.
  #MBEDTLS_CIPHER_NONE, если `ctx` не был инициализирован.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21125):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_get_type(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-747) · [LMX adapter: crypto.lm2:21118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21118)

  Источник: [cipher.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-739) · [LMX adapter: crypto.lm2:21118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21118) · [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-747) · [LMX adapter: crypto.lm2:21118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b179796b1a2fc1d).

  <a id="reading-method-capi_8b179796b1a2fc1d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9915)

  Эта function извлекает structure информации о шифре, связанную с данным именем шифра.

  **Результат:** structure информации о шифре, связанная с данным `cipher_name.`
  `NULL` , если соответствующая информация о шифре не найдена.

  **Форма вызова [`mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9915):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_from_string(input_cipher_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  </details>

  **Реализация C:** [cipher.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-100)

  Источник: [cipher.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-392) · [LMX adapter: crypto.lm2:9907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9907) · [cipher.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-403) · [LMX adapter: crypto.lm2:9907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9907)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_82bd8495eadeb6ba).

  <a id="reading-method-capi_82bd8495eadeb6ba"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9964)

  Эта function извлекает structure информации о шифре, связанную с данным type шифра.

  **Результат:** structure информации о шифре, связанная с данным `cipher_type.`
  `NULL` , если соответствующая информация о шифре не найдена.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9964):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_from_type(input_cipher_type)
  ```

  **Реализация C:** [cipher.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-86)

  Источник: [cipher.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-405) · [LMX adapter: crypto.lm2:9956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9956) · [cipher.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-415) · [LMX adapter: crypto.lm2:9956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dcf590484b53af57).

  <a id="reading-method-capi_dcf590484b53af57"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L10557)

  Эта function извлекает structure информации о шифре, связанную с данным шифром ID, размером ключа и режимом.

  **Результат:** structure информации о шифре, связанная с данным `cipher_id.`
  `NULL` , если соответствующая информация о шифре не найдена.

  **Форма вызова [`mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L10557):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_from_values(input_cipher_id input_key_bitlen input_mode)
  ```

  **Реализация C:** [cipher.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-118)

  Источник: [cipher.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-417) · [LMX adapter: crypto.lm2:10544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10544) · [cipher.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-431) · [LMX adapter: crypto.lm2:10544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_988219325a09d819).

  <a id="reading-method-capi_988219325a09d819"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L21213)

  Эта function возвращает размер блока данной информационной structure шифра в byte.

  **Результат:** Размер блока шифра.
  `1`, если шифр является потоковым.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L21213):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_block_size(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-545) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  Источник: [cipher.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-535) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206) · [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-545) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f1357dd5b052c4a1).

  <a id="reading-method-capi_f1357dd5b052c4a1"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21220)

  Эта function возвращает размер IV или nonce для информационной structure шифрования в byte.

  **Результат:** Рекомендуемый размер IV.
  `0` для шифров, не использующих IV или nonce.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L21220):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_iv_size(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-525) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  Источник: [cipher.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-515) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206) · [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-525) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e7dab7c64b802dd).

  <a id="reading-method-capi_3e7dab7c64b802dd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21228)

  Получите размер ключа для информационной structure шифрования.

  **Результат:** Длина ключа в bit.
  Для шифров переменного размера это длина по умолчанию.
  Для DES сюда входят bit четности.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21228):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_key_bitlen(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-484) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  Источник: [cipher.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-473) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206) · [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-484) · [LMX adapter: crypto.lm2:21206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_016a51ae39592fb4).

  <a id="reading-method-capi_016a51ae39592fb4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L21191)

  Получите режим работы для информационной structure шифрования.

  **Результат:** Режим шифрования (`MBEDTLS_MODE_xxx`).
  #MBEDTLS_MODE_NONE, если `info` — `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L21191):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_mode(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-463) · [LMX adapter: crypto.lm2:21184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21184)

  Источник: [cipher.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-454) · [LMX adapter: crypto.lm2:21184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21184) · [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-463) · [LMX adapter: crypto.lm2:21184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21184)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6379cbfd616f30cb).

  <a id="reading-method-capi_6379cbfd616f30cb"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21162)

  Получите удобочитаемое имя для информационной structure шифра.

  **Результат:** Имя шифра, которое представляет собой удобочитаемую string со статической продолжительностью хранения.
  `NULL`, если `info` равен `NULL.`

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21162):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_name(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-505) · [LMX adapter: crypto.lm2:21154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21154)

  Источник: [cipher.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-494) · [LMX adapter: crypto.lm2:21154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21154) · [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-505) · [LMX adapter: crypto.lm2:21154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2baa5c43db5e7dc3).

  <a id="reading-method-capi_2baa5c43db5e7dc3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21202)

  Получите идентификатор информационной structure шифра.

  **Результат:** Полный идентификатор шифра (`MBEDTLS_CIPHER_xxx`).
  #MBEDTLS_CIPHER_NONE, если `info` — `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21202):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_info_get_type(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-444) · [LMX adapter: crypto.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21195)

  Источник: [cipher.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-435) · [LMX adapter: crypto.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21195) · [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-444) · [LMX adapter: crypto.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00ce75ae59fe2d2e).

  <a id="reading-method-capi_00ce75ae59fe2d2e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L21889)

  Эта function инициализирует `ctx` как NONE.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L21889):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_init(input_ctx)
  ```

  **Реализация C:** [cipher.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-202)

  Источник: [cipher.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-593) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876) · [cipher.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-598) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5405aee85c4e6ff5).

  <a id="reading-method-capi_5405aee85c4e6ff5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L20741)

  Эта function получает список шифров, поддерживаемых модулем общего шифрования.

  **Результат:** Статически выделенный array идентификаторов шифрования type cipher_type_t. Последняя запись равна нулю.

  **Форма вызова [`mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L20741):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для любого идентификатора шифрования в возвращаемом списке вы можете получить соответствующую общую structure информации о шифре с помощью mbedtls_cipher_info_from_type(), которую затем можно использовать для подготовки context шифрования с помощью mbedtls_cipher_setup().

  </details>

  **Реализация C:** [cipher.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-65)

  Источник: [cipher.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-377) · [LMX adapter: crypto.lm2:20734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20734) · [cipher.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-390) · [LMX adapter: crypto.lm2:20734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d1ae7bfb2d41dbd7).

  <a id="reading-method-capi_d1ae7bfb2d41dbd7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L21872)

  Эта function сбрасывает состояние шифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L21872):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_reset(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При использовании шифров, отличных от AEAD, порядок вызовов каждого сообщения следующий:
  1. mbedtls_cipher_set_iv() , если в режиме используется IV/nonce; 2. mbedtls_cipher_reset();
  3. mbedtls_cipher_update() ноль, один или несколько раз; 4. mbedtls_cipher_finish_padded() (рекомендуется для расшифровки, если в режиме используется дополнение) или mbedtls_cipher_finish().
  .
  Эту последовательность можно повторить для шифрования или дешифрования нескольких сообщений с помощью одного и того же ключа.

  Примечание. При использовании шифров AEAD порядок вызовов каждого сообщения следующий:
  1. mbedtls_cipher_set_iv() , если в режиме используется IV/nonce; 2. mbedtls_cipher_reset();
  3. mbedtls_cipher_update_ad();
  4. mbedtls_cipher_update() ноль, один или несколько раз; 5. mbedtls_cipher_finish() ( или mbedtls_cipher_finish_padded());
  6. mbedtls_cipher_check_tag() ( для расшифровки) или mbedtls_cipher_write_tag() (для шифрования).
  .
  Эту последовательность можно повторить для шифрования или дешифрования нескольких сообщений с помощью одного и того же ключа.

  </details>

  **Реализация C:** [cipher.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-512)

  Источник: [cipher.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-883) · [LMX adapter: crypto.lm2:21858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21858) · [cipher.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-916) · [LMX adapter: crypto.lm2:21858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d501e3ac9f4d9ec).

  <a id="reading-method-capi_3d501e3ac9f4d9ec"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L14618)

  Эта function устанавливает вектор инициализации (IV) или nonce.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L14618):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_set_iv(input_ctx input_iv input_iv_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Некоторые шифры не используют IV и nonce. Для этих шифров эта function не имеет никакого эффекта.

  Примечание. Для #MBEDTLS_CIPHER_CHACHA20 длина nonce должна быть 12, а начальное значение счетчика — 0.

  Примечание. Для #MBEDTLS_CIPHER_CHACHA20_POLY1305 длина nonce должна быть 12.

  </details>

  **Реализация C:** [cipher.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-413)

  Источник: [cipher.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-855) · [LMX adapter: crypto.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14604) · [cipher.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-879) · [LMX adapter: crypto.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58779f49ed6ac044).

  <a id="reading-method-capi_58779f49ed6ac044"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L14800)

  Эта function устанавливает режим заполнения для режимов шифрования, использующих дополнение.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE, если выбранный режим заполнения не поддерживается.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA, если режим шифрования не поддерживает заполнение.

  **Форма вызова [`mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L14800):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_set_padding_mode(input_ctx input_mode)
  ```

  **Реализация C:** [cipher.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1148)

  Источник: [cipher.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-836) · [LMX adapter: crypto.lm2:14789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14789) · [cipher.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-851) · [LMX adapter: crypto.lm2:14789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0644fe4935f7f8e2).

  <a id="reading-method-capi_0644fe4935f7f8e2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14568)

  Эта function устанавливает ключ, который будет использоваться в данном context.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  error code, зависящий от шифрования, в случае сбоя.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14568):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_setkey(input_ctx input_key input_key_bitlen input_operation)
  ```

  **Реализация C:** [cipher.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-303)

  Источник: [cipher.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-814) · [LMX adapter: crypto.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14552) · [cipher.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-830) · [LMX adapter: crypto.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c8ce7dbff99b5d37).

  <a id="reading-method-capi_c8ce7dbff99b5d37"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L14816)

  Эта function подготавливает context шифрования для использования с данным примитивом шифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED, если выделение context, специфичного для шифрования, не удалось.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L14816):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_setup(input_ctx input_cipher_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После вызова этой function вы должны вызвать mbedtls_cipher_setkey() и, если в режиме используется дополнение, mbedtls_cipher_set_padding_mode(), то для каждого сообщения, которое необходимо зашифровать или расшифровать с помощью этого ключа, либо:
  - mbedtls_cipher_crypt() для одноразовой обработки в режимах, отличных от AEAD;
  - mbedtls_cipher_auth_encrypt_ext() или mbedtls_cipher_auth_decrypt_ext() для однократной обработки с режимами AEAD или NIST_KW;
  - для обработки нескольких частей см. документацию mbedtls_cipher_reset().

  </details>

  **Реализация C:** [cipher.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-246)

  Источник: [cipher.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-612) · [LMX adapter: crypto.lm2:14805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14805) · [cipher.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-638) · [LMX adapter: crypto.lm2:14805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5afa9db0ac1f81d8).

  <a id="reading-method-capi_5afa9db0ac1f81d8"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14835)

  Эта function инициализирует context шифрования для использования на основе PSA с заданным примитивом шифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED, если выделение context, специфичного для шифрования, не удалось.

  **Форма вызова [`mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14835):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_setup_psa(input_ctx input_cipher_info input_taglen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела и будет удалена в будущей версии библиотеки.
  Вместо этого используйте psa_aead_xxx() / psa_cipher_xxx()  напрямую.

  примечание: информацию о PSA см. в #MBEDTLS_USE_PSA_CRYPTO.

  </details>

  **Реализация C:** [cipher.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-268)

  Источник: [cipher.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-643) · [LMX adapter: crypto.lm2:14821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14821) · [cipher.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-669) · [LMX adapter: crypto.lm2:14821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_68cf3c1d31798689).

  <a id="reading-method-capi_68cf3c1d31798689"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L14784)

  Общая function обновления шифра. Он шифрует или дешифрует, используя заданный context шифрования. Записывает на вывод как можно больше блоков данных размером с блок. Любые данные, которые не могут быть записаны немедленно, либо добавляются в следующий блок, либо сбрасываются при вызове mbedtls_cipher_finish() или mbedtls_cipher_finish_padded(). Исключение: для MBEDTLS_MODE_ECB ожидается размер одного блока. Например, 16 byte для AES.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE — неподдерживаемый режим шифрования.
  error code, зависящий от шифрования, в случае сбоя.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L14784):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_update(input_ctx input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  </details>

  **Реализация C:** [cipher.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-580)

  Источник: [cipher.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-935) · [LMX adapter: crypto.lm2:14761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14761) · [cipher.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-965) · [LMX adapter: crypto.lm2:14761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_083dd5f2ce287d85).

  <a id="reading-method-capi_083dd5f2ce287d85"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14585)

  Эта function добавляет дополнительные данные для шифров AEAD. В настоящее время поддерживается GCM и ChaCha20+Poly1305.

  **Результат:** `0` об успехе.
  Конкретный error code при сбое.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14585):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_update_ad(input_ctx input_ad input_ad_len)
  ```

  **Реализация C:** [cipher.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-532)

  Источник: [cipher.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-919) · [LMX adapter: crypto.lm2:14573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14573) · [cipher.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-931) · [LMX adapter: crypto.lm2:14573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d7b6f697badda5b).

  <a id="reading-method-capi_3d7b6f697badda5b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14915)

  Эта function записывает тег для шифров AEAD. В настоящее время поддерживается GCM и ChaCha20+Poly1305. Его необходимо вызывать после mbedtls_cipher_finish() или mbedtls_cipher_finish_padded().

  **Результат:** `0` об успехе.
  Конкретный error code при сбое.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14915):**

  ```lm2
  crypto.mbedtls\mbedtls_cipher_write_tag(input_ctx input_tag input_tag_len)
  ```

  **Реализация C:** [cipher.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1208)

  Источник: [cipher.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1062) · [LMX adapter: crypto.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14901) · [cipher.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1079) · [LMX adapter: crypto.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14901)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cb9f563a19685326).

  <a id="reading-method-capi_cb9f563a19685326"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L11821)

  Сообщите, готов ли PSA к этому шифру.

  **Результат:** 1, если PSA может обрабатывать `cipher_alg`, 0 , в противном случае.

  **Форма вызова [`psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L11821):**

  ```lm2
  crypto.mbedtls\psa_can_do_cipher(input_key_type input_cipher_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: При использовании встроенной версии ядра PSA (т.е.
  #MBEDTLS_PSA_CRYPTO_C установлен), на данный момент эта function проверяет только состояние подсистемы драйвера, а не type ключа и алгоритм.
  Это может быть улучшено в будущем.

  </details>

  **Реализация C:** [psa_crypto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-293)

  Источник: [crypto_extra.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-782) · [LMX adapter: crypto.lm2:11812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11812) · [crypto_extra.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-795) · [LMX adapter: crypto.lm2:11812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11812)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e76845ff367ff0c).

  <a id="reading-method-capi_4e76845ff367ff0c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22580)

  Прервать операцию шифрования.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22580):**

  ```lm2
  crypto.mbedtls\psa_cipher_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_cipher_encrypt_setup() или psa_cipher_decrypt_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции, как описано в #psa_cipher_operation_t.

  В частности, вызов psa_cipher_abort() после завершения операции вызовом psa_cipher_abort() или psa_cipher_finish() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:4712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4712)

  Источник: [crypto.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2027) · [LMX adapter: crypto.lm2:22570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22570) · [crypto.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2052) · [LMX adapter: crypto.lm2:22570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d8d43102a6a6bd0).

  <a id="reading-method-capi_9d8d43102a6a6bd0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11421)

  Расшифруйте сообщение, используя симметричный шифр.

  **Результат:** #PSA_SUCCESS Успех.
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
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11421):**

  ```lm2
  crypto.mbedtls\psa_cipher_decrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function расшифровывает сообщение, зашифрованное симметричным шифром.

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4807)

  Источник: [crypto.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1641) · [LMX adapter: crypto.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11393) · [crypto.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1680) · [LMX adapter: crypto.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d17218fc232a490).

  <a id="reading-method-capi_6d17218fc232a490"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19006)

  Установите ключ для операции составного симметричного дешифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19006):**

  ```lm2
  crypto.mbedtls\psa_cipher_decrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по расшифровке сообщения симметричным шифром следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализировать object операции одним из method, описанных в документации для #psa_cipher_operation_t, например.
  #PSA_CIPHER_OPERATION_INIT.
  -# Вызовите psa_cipher_decrypt_setup(), чтобы указать алгоритм и ключ.
  -# Вызовите psa_cipher_set_iv() с IV (вектором инициализации) для расшифровки. Если IV добавлен к зашифрованному тексту, вы можете вызвать psa_cipher_update() для buffer, содержащего IV, за которым следует начало сообщения.
  -# Вызовите psa_cipher_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения.
  -# Вызов psa_cipher_finish().

  Если ошибка возникает на любом этапе после вызова psa_cipher_decrypt_setup(), операцию необходимо будет сбросить вызовом psa_cipher_abort(). Приложение может вызвать psa_cipher_abort() в любое время после инициализации операции.

  После успешного вызова psa_cipher_decrypt_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Успешный вызов psa_cipher_finish().
  - Вызов psa_cipher_abort().

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4511)

  Источник: [crypto.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1791) · [LMX adapter: crypto.lm2:18986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18986) · [crypto.h:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1850) · [LMX adapter: crypto.lm2:18986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_325aff741c88a7be).

  <a id="reading-method-capi_325aff741c88a7be"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11443)

  Зашифруйте сообщение, используя симметричный шифр.

  **Результат:** #PSA_SUCCESS Успех.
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
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11443):**

  ```lm2
  crypto.mbedtls\psa_cipher_encrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function шифрует сообщение случайным IV (вектором инициализации). Используйте интерфейс многочастной операции с
  object #psa_cipher_operation_t для предоставления других форм IV.

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4730)

  Источник: [crypto.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1594) · [LMX adapter: crypto.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11393) · [crypto.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1633) · [LMX adapter: crypto.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6f2991f788df8c86).

  <a id="reading-method-capi_6f2991f788df8c86"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19024)

  Установите ключ для операции многочастного симметричного шифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19024):**

  ```lm2
  crypto.mbedtls\psa_cipher_encrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по шифрованию сообщения симметричным шифром следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализировать object операции одним из method, описанных в документации для #psa_cipher_operation_t, например.
  #PSA_CIPHER_OPERATION_INIT.
  -# Вызовите psa_cipher_encrypt_setup(), чтобы указать алгоритм и ключ.
  -# Вызовите psa_cipher_generate_iv() или psa_cipher_set_iv(), чтобы сгенерировать или установить IV (вектор инициализации). Вам следует использовать psa_cipher_generate_iv(), если протокол, который вы реализуете, не требует определенного значения IV.
  -# Вызовите psa_cipher_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения.
  -# Вызов psa_cipher_finish().

  Если ошибка возникает на любом этапе после вызова psa_cipher_encrypt_setup(), операцию необходимо будет сбросить вызовом psa_cipher_abort(). Приложение может вызвать psa_cipher_abort() в любое время после инициализации операции.

  После успешного вызова psa_cipher_encrypt_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Успешный вызов psa_cipher_finish().
  - Вызов psa_cipher_abort().

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4504)

  Источник: [crypto.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1728) · [LMX adapter: crypto.lm2:18986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18986) · [crypto.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1787) · [LMX adapter: crypto.lm2:18986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ed99954391c9975).

  <a id="reading-method-capi_8ed99954391c9975"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19073)

  Завершите шифрование или расшифровку сообщения в операции шифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Общий входной размер, передаваемый в эту операцию, недопустим для данного конкретного алгоритма. Например, алгоритм основан на блочном шифре и требует целого числа блоков, но общий входной размер не кратен размеру блока.
  #PSA_ERROR_INVALID_PADDING Это операция расшифровки для алгоритма, включающего заполнение, а зашифрованный текст не содержит допустимого заполнения.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным с установленным IV, если это необходимо для алгоритма), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19073):**

  ```lm2
  crypto.mbedtls\psa_cipher_finish(input_operation input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_cipher_encrypt_setup() или psa_cipher_decrypt_setup() перед вызовом этой function. Выбор function настройки определяет, будет ли эта function шифровать или расшифровывать входные данные.

  Эта function завершает шифрование или дешифрование сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_cipher_update().

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  </details>

  **Реализация C:** [psa_crypto.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4659)

  Источник: [crypto.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1977) · [LMX adapter: crypto.lm2:19051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19051) · [crypto.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2022) · [LMX adapter: crypto.lm2:19051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0aa5a005dd92a45).

  <a id="reading-method-capi_a0aa5a005dd92a45"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L19047)

  Создайте IV для операции симметричного шифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `iv` слишком мал.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, без установленного IV), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L19047):**

  ```lm2
  crypto.mbedtls\psa_cipher_generate_iv(input_operation input_iv input_iv_size input_iv_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует случайный IV (вектор инициализации), одноразовый номер или начальное значение счетчика для операции шифрования в зависимости от выбранного алгоритма, type ключа и размера ключа.

  Приложение должно вызвать psa_cipher_encrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  </details>

  **Реализация C:** [psa_crypto.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4518)

  Источник: [crypto.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1854) · [LMX adapter: crypto.lm2:19029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19029) · [crypto.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1888) · [LMX adapter: crypto.lm2:19029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_98aeb11187970db1).

  <a id="reading-method-capi_98aeb11187970db1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20795)

  Возвращает начальное значение для object операции шифрования.

  **Форма вызова [`psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20795):**

  ```lm2
  crypto.mbedtls\psa_cipher_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-121) · [LMX adapter: crypto.lm2:20789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20789)

  Источник: [crypto.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1724) · [LMX adapter: crypto.lm2:20789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20789) · [crypto.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1726) · [LMX adapter: crypto.lm2:20789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7a36fee4801cd2d).

  <a id="reading-method-capi_c7a36fee4801cd2d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L18954)

  Установите IV для операции симметричного шифрования или дешифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Размер `iv` неприемлем для выбранного алгоритма, или выбранный алгоритм не использует IV.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция шифрования без установленного IV), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L18954):**

  ```lm2
  crypto.mbedtls\psa_cipher_set_iv(input_operation input_iv input_iv_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает IV (вектор инициализации), nonce или начальное значение счетчика для операции шифрования или дешифрования.

  Приложение должно вызвать psa_cipher_encrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  Примечание. При шифровании приложения должны использовать psa_cipher_generate_iv() вместо этой function, если только не реализован протокол, требующий неслучайного IV.

  </details>

  **Реализация C:** [psa_crypto.c:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4575)

  Источник: [crypto.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1893) · [LMX adapter: crypto.lm2:18937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18937) · [crypto.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1929) · [LMX adapter: crypto.lm2:18937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_045e22e0f0cba5bf).

  <a id="reading-method-capi_045e22e0f0cba5bf"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L18981)

  Зашифруйте или дешифруйте фрагмент сообщения в ходе активной операции шифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным с установленным IV, если это необходимо для алгоритма), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L18981):**

  ```lm2
  crypto.mbedtls\psa_cipher_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом этой function необходимо:
  1. Вызовите psa_cipher_encrypt_setup() или psa_cipher_decrypt_setup().
  Выбор function настройки определяет, будет ли эта function шифровать или расшифровывать входные данные.
  2. Если алгоритм требует IV, вызовите psa_cipher_generate_iv() (рекомендуется при шифровании) или psa_cipher_set_iv().

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  </details>

  **Реализация C:** [psa_crypto.c:4616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4616)

  Источник: [crypto.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1933) · [LMX adapter: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18959) · [crypto.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1970) · [LMX adapter: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89610bd35ae5e94f).

  <a id="reading-method-capi_89610bd35ae5e94f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L432)

  Очистите context шифрования/дешифрования.

  **Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

  **Форма вызова [`apr_crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L432):**

  ```lm2
  crypto.apr_util\crypto_block_cleanup(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После очистки context можно использовать повторно, если это необходимо.

  </details>

  **Реализация C:** [apr_crypto.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-635)

  Источник: [apr_crypto.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-475) · [LMX adapter: crypto.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-425) · [apr_crypto.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-481) · [LMX adapter: crypto.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_dc907dbef6cca061).

  <a id="reading-method-capi_dc907dbef6cca061"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L380)

  Расшифруйте данные, предоставленные входом, и запишите их на выход.

  **Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L380):**

  ```lm2
  crypto.apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_decrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

  </details>

  **Реализация C:** [apr_crypto.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-598)

  Источник: [apr_crypto.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-432) · [LMX adapter: crypto.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-365) · [apr_crypto.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-450) · [LMX adapter: crypto.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_569a026a2aa8cecc).

  <a id="reading-method-capi_569a026a2aa8cecc"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L409)

  Расшифруйте окончательный блок данных, запишите его.

  **Результат:** APR_ECRYPT, если произошла ошибка.
  APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L409):**

  ```lm2
  crypto.apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_decrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_decrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_decrypt_init().

  </details>

  **Реализация C:** [apr_crypto.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-623)

  Источник: [apr_crypto.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-454) · [LMX adapter: crypto.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-396) · [apr_crypto.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-472) · [LMX adapter: crypto.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_468ea2c610d6aff7).

  <a id="reading-method-capi_468ea2c610d6aff7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L213)

  Инициализируйте context для расшифровки произвольных данных с использованием заданного ключа.

  **Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
  Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L213):**

  ```lm2
  crypto.apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
  *ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

  </details>

  **Реализация C:** [apr_crypto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-573)

  Источник: [apr_crypto.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-415) · [LMX adapter: crypto.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-197) · [apr_crypto.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-428) · [LMX adapter: crypto.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_35829cc15b231c92).

  <a id="reading-method-capi_35829cc15b231c92"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L391)

  Зашифруйте данные, предоставленные на входе, и запишите их на выход.

  **Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L391):**

  ```lm2
  crypto.apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_encrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

  </details>

  **Реализация C:** [apr_crypto.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-529)

  Источник: [apr_crypto.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-372) · [LMX adapter: crypto.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-365) · [apr_crypto.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-390) · [LMX adapter: crypto.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_241950f06d7beae7).

  <a id="reading-method-capi_241950f06d7beae7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L420)

  Зашифровать окончательный блок данных и записать его.

  **Результат:** APR_ECRYPT, если произошла ошибка.
  APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L420):**

  ```lm2
  crypto.apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_encrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_encrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_encrypt_init().

  </details>

  **Реализация C:** [apr_crypto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-554)

  Источник: [apr_crypto.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-394) · [LMX adapter: crypto.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-396) · [apr_crypto.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-412) · [LMX adapter: crypto.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_57b358449166ca40).

  <a id="reading-method-capi_57b358449166ca40"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L192)

  Инициализируйте context для шифрования произвольных данных с использованием заданного ключа.

  **Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
  Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L192):**

  ```lm2
  crypto.apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
  *ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

  </details>

  **Реализация C:** [apr_crypto.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-504)

  Источник: [apr_crypto.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-352) · [LMX adapter: crypto.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-174) · [apr_crypto.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-368) · [LMX adapter: crypto.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3786d98a675ecaa6).

  <a id="reading-method-capi_3786d98a675ecaa6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key` | DES использует ключ из 8 байт; 2-`key` Triple DES — `key`[16], 3-`key` — `key`[24]. Setkey подготавливает context к encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB обрабатывает 8 байтов; CBC получает `length`, кратную 8, и изменяемый `iv`[8]. `mode` выбирает направление. |
| `SK`, `verbose` | Низкоуровневый setkey записывает schedule в `SK`; `verbose` включает вывод результатов самопроверки. |

- [`crypto.mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15134)

  3DES-CBC буферное шифрование/дешифрование

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_DES_INVALID_INPUT_LENGTH.

  **Форма вызова [`mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15134):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-724)

  Источник: [des.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-321) · [LMX adapter: crypto.lm2:15117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15117) · [des.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-346) · [LMX adapter: crypto.lm2:15117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dd23677cfb29aefc).

  <a id="reading-method-capi_dd23677cfb29aefc"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15068)

  3DES-ECB блочное шифрование/дешифрование

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15068):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-682)

  Источник: [des.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-302) · [LMX adapter: crypto.lm2:15057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15057) · [des.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-316) · [LMX adapter: crypto.lm2:15057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e7059e8ef9a328bd).

  <a id="reading-method-capi_e7059e8ef9a328bd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21916)

  Очистить context Triple-DES

  **Форма вызова [`mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21916):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-284)

  Источник: [des.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-102) · [LMX adapter: crypto.lm2:21911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21911) · [des.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-111) · [LMX adapter: crypto.lm2:21911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7dc90e8e7708e275).

  <a id="reading-method-capi_7dc90e8e7708e275"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21922)

  Инициализировать context Triple-DES

  **Форма вызова [`mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21922):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-279)

  Источник: [des.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-91) · [LMX adapter: crypto.lm2:21911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21911) · [des.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-100) · [LMX adapter: crypto.lm2:21911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a2bce947d6edf41e).

  <a id="reading-method-capi_a2bce947d6edf41e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15082)

  Расписание ключей Triple-DES (bit 112, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15082):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_set2key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-529)

  Источник: [des.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-204) · [LMX adapter: crypto.lm2:15073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15073) · [des.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-217) · [LMX adapter: crypto.lm2:15073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_907770f0981a5656).

  <a id="reading-method-capi_907770f0981a5656"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15090)

  Расписание ключей Triple-DES (bit 112, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15090):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_set2key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-515)

  Источник: [des.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-188) · [LMX adapter: crypto.lm2:15073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15073) · [des.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-201) · [LMX adapter: crypto.lm2:15073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_34586ce921fb7f56).

  <a id="reading-method-capi_34586ce921fb7f56"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15104)

  Расписание ключей Triple-DES (bit 168, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15104):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_set3key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-579)

  Источник: [des.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-236) · [LMX adapter: crypto.lm2:15095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15095) · [des.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-249) · [LMX adapter: crypto.lm2:15095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02c1e63c8fdb90f5).

  <a id="reading-method-capi_02c1e63c8fdb90f5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15112)

  Расписание ключей Triple-DES (bit 168, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15112):**

  ```lm2
  crypto.mbedtls\mbedtls_des3_set3key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-565)

  Источник: [des.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-220) · [LMX adapter: crypto.lm2:15095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15095) · [des.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-233) · [LMX adapter: crypto.lm2:15095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_229cbe434f3ec066).

  <a id="reading-method-capi_229cbe434f3ec066"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15193)

  DES-CBC буферное шифрование/дешифрование

  **Форма вызова [`mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15193):**

  ```lm2
  crypto.mbedtls\mbedtls_des_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-626)

  Источник: [des.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-271) · [LMX adapter: crypto.lm2:15177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15177) · [des.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-294) · [LMX adapter: crypto.lm2:15177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_009465f4070500e7).

  <a id="reading-method-capi_009465f4070500e7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15150)

  DES-ECB блочное шифрование/дешифрование

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15150):**

  ```lm2
  crypto.mbedtls\mbedtls_des_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-594)

  Источник: [des.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-252) · [LMX adapter: crypto.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15139) · [des.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-266) · [LMX adapter: crypto.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d81a5e1347a6a7f).

  <a id="reading-method-capi_3d81a5e1347a6a7f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L21932)

  Очистить context DES

  **Форма вызова [`mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L21932):**

  ```lm2
  crypto.mbedtls\mbedtls_des_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-270)

  Источник: [des.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-80) · [LMX adapter: crypto.lm2:21927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21927) · [des.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-89) · [LMX adapter: crypto.lm2:21927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f4b3eb52fe7bb706).

  <a id="reading-method-capi_f4b3eb52fe7bb706"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L21938)

  Инициализировать context DES

  **Форма вызова [`mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L21938):**

  ```lm2
  crypto.mbedtls\mbedtls_des_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-265)

  Источник: [des.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-69) · [LMX adapter: crypto.lm2:21927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21927) · [des.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-78) · [LMX adapter: crypto.lm2:21927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e29412e78e09478).

  <a id="reading-method-capi_3e29412e78e09478"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10001)

  Убедитесь, что четность ключа для данного ключа нечетна.

  **Результат:** 0 — четность в порядке, 1 — если четность неправильная.

  **Форма вызова [`mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10001):**

  ```lm2
  crypto.mbedtls\mbedtls_des_key_check_key_parity(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключи DES имеют длину 56, но каждый byte дополняется bit четности для обеспечения проверки.

  Проверяет четность данного ключа, возвращает 1 в случае ошибки, 0 в случае SUCCESS.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-324)

  Источник: [des.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-321) · [des.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-127) · [LMX adapter: crypto.lm2:9994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6dab15e1dc48b479).

  <a id="reading-method-capi_6dab15e1dc48b479"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10008)

  Убедитесь, что ключ не является слабым или полуслабым ключом DES.

  **Результат:** 0, если слабый ключ не найден, 1, если слабый ключ идентифицирован.

  **Форма вызова [`mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10008):**

  ```lm2
  crypto.mbedtls\mbedtls_des_key_check_weak(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-381)

  Источник: [des.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-144) · [LMX adapter: crypto.lm2:9994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9994) · [des.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-156) · [LMX adapter: crypto.lm2:9994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bb7e243644fc8284).

  <a id="reading-method-capi_bb7e243644fc8284"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L22830)

  Установите четность ключа для данного ключа на нечетную.

  **Форма вызова [`mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L22830):**

  ```lm2
  crypto.mbedtls\mbedtls_des_key_set_parity(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключи DES имеют длину 56, но каждый byte дополняется bit четности, чтобы обеспечить проверку.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-312)

  Источник: [des.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-113) · [LMX adapter: crypto.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22825) · [des.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-125) · [LMX adapter: crypto.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8645e35c3965a0e6).

  <a id="reading-method-capi_8645e35c3965a0e6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10249)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10249):**

  ```lm2
  crypto.mbedtls\mbedtls_des_self_test(input_verbose)
  ```

  <a id="worked-capi_7e7511bfd0c09f6e"></a>
  **Пример на LMX · `mbedtls_des_self_test`**

  Проверим `DES` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_des_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [des.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-834)

  Источник: [des.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-831) · [des.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-371) · [LMX adapter: crypto.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e7511bfd0c09f6e).

  <a id="reading-method-capi_7e7511bfd0c09f6e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L20717)

  Внутренняя function key expansion. Доступ к ней открыт только для возможности переопределения; см. MBEDTLS_DES_SETKEY_ALT.

  **Форма вызова [`mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L20717):**

  ```lm2
  crypto.mbedtls\mbedtls_des_setkey(input_SK input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-395)

  Источник: [des.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-354) · [LMX adapter: crypto.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20710) · [des.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-366) · [LMX adapter: crypto.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac827f391b4c7af5).

  <a id="reading-method-capi_ac827f391b4c7af5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15164)

  Расписание ключей DES (bit 56, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15164):**

  ```lm2
  crypto.mbedtls\mbedtls_des_setkey_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-474)

  Источник: [des.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-173) · [LMX adapter: crypto.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15155) · [des.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-186) · [LMX adapter: crypto.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89987a4d8ec29086).

  <a id="reading-method-capi_89987a4d8ec29086"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15172)

  Расписание ключей DES (bit 56, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15172):**

  ```lm2
  crypto.mbedtls\mbedtls_des_setkey_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-464)

  Источник: [des.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-158) · [LMX adapter: crypto.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15155) · [des.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-171) · [LMX adapter: crypto.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a09e28d08e980d39).

  <a id="reading-method-capi_a09e28d08e980d39"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`oid` — ASN.1 object identifier; `cipher_alg` принимает соответствующий mbedtls_cipher_type_t.

- [`crypto.mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12113)

  Перевести алгоритм шифрования OID в cipher_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12113):**

  ```lm2
  crypto.mbedtls\mbedtls_oid_get_cipher_alg(input_oid input_cipher_alg)
  ```

  <a id="worked-capi_13cf316e51bfea61"></a>
  **Пример на LMX · `mbedtls_oid_get_cipher_alg`**

  Проверим, успешно ли завершился вызов `mbedtls_oid_get_cipher_alg`.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_oid_get_cipher_alg(oid cipher_alg)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация через макрос:** [oid.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-705) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-697) · [LMX adapter: crypto.lm2:12104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12104) · [oid.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-705) · [LMX adapter: crypto.lm2:12104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_13cf316e51bfea61).

  <a id="reading-method-capi_13cf316e51bfea61"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
